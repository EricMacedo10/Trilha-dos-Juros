const https = require('https');

// URL do arquivo CSV oficial do Tesouro Nacional (atualizado diariamente).
// ⚠️  ATENÇÃO: o CSV NÃO está ordenado por data — as linhas chegam embaralhadas
//     por tipo de título. Estratégia correta: ler as primeiras ~1000 linhas
//     (que cobrem todas as datas recentes), achar a data mais alta, filtrar.
//     1000 linhas ≈ apenas 60-80KB do arquivo de 14MB (99.5% de economia de banda).
const CSV_URL = 'https://www.tesourotransparente.gov.br/ckan/dataset/df56aa42-484a-4a59-8184-7676580c81e3/resource/796d2059-14e9-44e3-80c9-2d9e30b405c1/download/precotaxatesourodireto.csv';

const REQUEST_TIMEOUT_MS = 15000;
const LINES_TO_SCAN = 1200; // ~80KB de download — garante cobertura de 3+ dias úteis

/** Converte DD/MM/YYYY → YYYY-MM-DD (ISO 8601) que o JS new Date() entende corretamente */
function ddmmToISO(dateStr) {
    if (!dateStr) return null;
    const parts = dateStr.split('/');
    if (parts.length !== 3) return dateStr;
    return `${parts[2]}-${parts[1].padStart(2,'0')}-${parts[0].padStart(2,'0')}`;
}

/** Converte data DD/MM/YYYY para inteiro YYYYMMDD para comparação simples */
function dateToInt(dateStr) {
    const parts = dateStr.split('/');
    if (parts.length !== 3) return 0;
    return parseInt(parts[2]) * 10000 + parseInt(parts[1]) * 100 + parseInt(parts[0]);
}

module.exports = async (req, res) => {
    // Cache Edge agressivo: Vercel serve do cache por 1h, revalida em background.
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Content-Type', 'application/json');
    res.setHeader('Cache-Control', 's-maxage=3600, stale-while-revalidate=86400');

    return new Promise((resolve) => {
        let buffer = '';
        let headerSkipped = false;
        let linesRead = 0;
        let allEntries = []; // [{date, name, maturity, rate, price}]
        let resolved = false;
        let req_handle = null;

        const finish = (statusCode, payload) => {
            if (resolved) return;
            resolved = true;
            if (req_handle) {
                try { req_handle.destroy(); } catch (_) {}
            }
            res.status(statusCode).json(payload);
            resolve();
        };

        // Processa o buffer acumulado e extrai as entradas válidas
        const processLines = () => {
            const lines = buffer.split('\n');
            buffer = lines.pop(); // mantém fragmento incompleto

            for (const raw of lines) {
                const line = raw.trim().replace(/\r$/, '');
                if (!line) continue;

                if (!headerSkipped) {
                    headerSkipped = true;
                    continue;
                }

                const cols = line.split(';');
                if (cols.length < 8) continue;

                const name     = cols[0].trim();
                const maturity = cols[1].trim();
                const baseDate = cols[2].trim();
                const buyRate  = parseFloat(cols[3].replace(',', '.'));
                const buyPrice = parseFloat(cols[5].replace(',', '.'));

                if (!name || !baseDate || isNaN(buyPrice) || buyPrice <= 0) continue;

                allEntries.push({ date: baseDate, name, maturity, rate: isNaN(buyRate) ? 0 : buyRate, price: buyPrice });
                linesRead++;
            }
        };

        // Constrói o JSON de resposta com os títulos da data mais recente
        const buildResponse = () => {
            if (allEntries.length === 0) {
                return finish(503, { error: 'Nenhum dado válido encontrado (possível dia não útil)' });
            }

            // Acha a data mais recente entre todos os registros lidos
            let latestDate = '';
            let latestInt  = 0;
            for (const e of allEntries) {
                const v = dateToInt(e.date);
                if (v > latestInt) { latestInt = v; latestDate = e.date; }
            }

            const bonds = allEntries
                .filter(e => e.date === latestDate)
                .map(e => {
                    const type = e.name.toLowerCase().includes('selic') ? 'selic'
                               : e.name.toLowerCase().includes('ipca')  ? 'ipca'
                               : 'pre';
                    return {
                        nm:           e.name,
                        ltapnmDate:   ddmmToISO(e.maturity), // YYYY-MM-DD para new Date() funcionar
                        annlRenmRate: e.rate,
                        invstmtVal:   e.price,
                        minInvestAmt: Math.max(parseFloat((e.price * 0.01).toFixed(2)), 30.00),
                        type,
                        TrsuryBondTyp: { nm: e.name }
                    };
                });

            finish(200, {
                response: {
                    TrsuryBondSery: {
                        TrsuryBond: bonds,
                        TrsuryBondMktSts: { nm: `Dados Oficiais (${latestDate})` }
                    }
                }
            });
        };

        const timeout = setTimeout(() => {
            // Timeout: mesmo assim tenta montar a resposta com o que coletou
            buildResponse();
        }, REQUEST_TIMEOUT_MS);

        req_handle = https.get(CSV_URL, (apiRes) => {
            if (apiRes.statusCode !== 200) {
                clearTimeout(timeout);
                finish(502, { error: `Tesouro Nacional retornou status ${apiRes.statusCode}` });
                return;
            }

            apiRes.on('data', (chunk) => {
                if (resolved) return;
                buffer += chunk.toString('latin1');
                processLines();

                // Após LINES_TO_SCAN linhas, temos dados suficientes → abortamos o download
                if (linesRead >= LINES_TO_SCAN) {
                    clearTimeout(timeout);
                    buildResponse();
                }
            });

            apiRes.on('end', () => {
                if (!resolved) {
                    processLines(); // processa qualquer fragmento final
                    clearTimeout(timeout);
                    buildResponse();
                }
            });

            apiRes.on('error', (err) => {
                clearTimeout(timeout);
                // Tenta responder com o que coletou até agora
                if (allEntries.length > 0) {
                    buildResponse();
                } else {
                    finish(500, { error: 'Erro de leitura do stream do Tesouro', details: err.message });
                }
            });
        });

        req_handle.on('error', (err) => {
            clearTimeout(timeout);
            finish(500, { error: 'Falha ao conectar com o Tesouro Nacional', details: err.message });
        });

        req_handle.setTimeout(REQUEST_TIMEOUT_MS, () => {
            clearTimeout(timeout);
            req_handle.destroy();
            if (allEntries.length > 0) buildResponse();
            else finish(504, { error: 'Timeout de conexão com o Tesouro Nacional' });
        });
    });
};
