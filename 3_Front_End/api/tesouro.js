const https = require('https');

// URL do arquivo CSV oficial do Tesouro Nacional (atualizado diariamente).
// A planilha tem ~14MB com TODO o histórico, mas a data mais recente fica no TOPO.
// Estratégia sênior: "Abort Inteligente de Stream" — lemos apenas os primeiros KB
// (linhas do dia D-1), detectamos quando a data muda e DESTRUÍMOS a conexão.
// Isso reduz o consumo de banda de 14MB para ~3-5KB por requisição.
const CSV_URL = 'https://www.tesourotransparente.gov.br/ckan/dataset/df56aa42-484a-4a59-8184-7676580c81e3/resource/796d2059-14e9-44e3-80c9-2d9e30b405c1/download/precotaxatesourodireto.csv';

// Timeout de segurança: se o governo demorar mais que 10s, retorna erro controlado.
const REQUEST_TIMEOUT_MS = 10000;

/**
 * Processa uma linha do CSV e a transforma num objeto de título.
 * Formato do CSV: Tipo Titulo;Data Vencimento;Data Base;Taxa Compra Manha;
 *                 Taxa Venda Manha;PU Compra Manha;PU Venda Manha;PU Base Manha
 */
function parseBond(line) {
    const cols = line.split(';');
    if (cols.length < 8) return null;

    const name = cols[0].trim();
    const maturity = cols[1].trim();
    const baseDate = cols[2].trim();
    const buyRate = parseFloat(cols[3].replace(',', '.'));
    const buyPrice = parseFloat(cols[5].replace(',', '.'));

    if (!name || !buyPrice || isNaN(buyPrice) || buyPrice <= 0) return null;

    const type = name.toLowerCase().includes('selic') ? 'selic'
               : name.toLowerCase().includes('ipca') ? 'ipca'
               : 'pre';

    return {
        nm: name,
        ltapnmDate: maturity,
        annlRenmRate: isNaN(buyRate) ? 0 : buyRate,
        invstmtVal: buyPrice,
        minInvestAmt: Math.max(parseFloat((buyPrice * 0.01).toFixed(2)), 30.00),
        type,
        TrsuryBondTyp: { nm: name },
        _baseDate: baseDate
    };
}

module.exports = async (req, res) => {
    // Cache Edge agressivo: Vercel serve do cache por 1h, revalida em background.
    // Isso garante que os usuários recebam uma resposta em <10ms na maioria das vezes.
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Content-Type', 'application/json');
    res.setHeader('Cache-Control', 's-maxage=3600, stale-while-revalidate=86400');

    return new Promise((resolve) => {
        let buffer = '';
        let headerSkipped = false;
        let latestDate = null;
        let bonds = [];
        let resolved = false;
        let req_handle = null;

        // Função de encerramento: envia a resposta e destrói o stream imediatamente.
        const finish = (statusCode, payload) => {
            if (resolved) return;
            resolved = true;
            if (req_handle) {
                try { req_handle.destroy(); } catch (_) {}
            }
            res.status(statusCode).json(payload);
            resolve();
        };

        const timeout = setTimeout(() => {
            finish(504, { error: 'Timeout ao conectar com o Tesouro Nacional' });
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
                const lines = buffer.split('\n');
                // Mantém o fragmento incompleto no buffer para a próxima iteração.
                buffer = lines.pop();

                for (const rawLine of lines) {
                    const line = rawLine.trim().replace(/\r$/, '');
                    if (!line) continue;

                    // Pula o cabeçalho (primeira linha do CSV).
                    if (!headerSkipped) {
                        headerSkipped = true;
                        continue;
                    }

                    const bond = parseBond(line);
                    if (!bond) continue;

                    const { _baseDate, ...cleanBond } = bond;

                    if (latestDate === null) {
                        // Define a data mais recente com a primeira linha de dados válida.
                        latestDate = _baseDate;
                    }

                    if (_baseDate === latestDate) {
                        bonds.push(cleanBond);
                    } else {
                        // A data mudou → chegamos ao fim dos dados de hoje.
                        // ABORT: destruímos o stream. Missão cumprida em ~3KB de download.
                        clearTimeout(timeout);
                        finish(200, {
                            response: {
                                TrsuryBondSery: {
                                    TrsuryBond: bonds,
                                    TrsuryBondMktSts: { nm: `Dados Oficiais (${latestDate})` }
                                }
                            }
                        });
                        return;
                    }
                }
            });

            apiRes.on('end', () => {
                // Chegamos ao fim do arquivo sem mudança de data (improvável, mas cobre o caso).
                clearTimeout(timeout);
                if (bonds.length > 0) {
                    finish(200, {
                        response: {
                            TrsuryBondSery: {
                                TrsuryBond: bonds,
                                TrsuryBondMktSts: { nm: `Dados Oficiais (${latestDate})` }
                            }
                        }
                    });
                } else {
                    finish(503, { error: 'Nenhum título disponível no momento (possível dia não útil)' });
                }
            });

            apiRes.on('error', (err) => {
                clearTimeout(timeout);
                finish(500, { error: 'Erro de leitura do stream do Tesouro', details: err.message });
            });
        });

        req_handle.on('error', (err) => {
            clearTimeout(timeout);
            finish(500, { error: 'Falha ao conectar com o Tesouro Nacional', details: err.message });
        });

        req_handle.setTimeout(REQUEST_TIMEOUT_MS, () => {
            clearTimeout(timeout);
            req_handle.destroy();
            finish(504, { error: 'Timeout de conexão com o Tesouro Nacional' });
        });
    });
};
