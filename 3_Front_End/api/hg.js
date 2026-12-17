/**
 * hg.js — Serverless Edge Proxy de Mercado (Custo Zero $0/mês)
 * Trilha dos Juros
 * 
 * Substitui a API paga da HG Brasil:
 *   - Se chamado com ?symbol=XXX (ex: PETR4, MXRF11, BBAS3): busca cotação e variação via Yahoo Finance / Brapi.
 *   - Se chamado sem símbolo: busca AwesomeAPI (Moedas/BTC) + Yahoo Finance (Ibov/Índices) em tempo real.
 *   - Formata a resposta no mesmo padrão JSON legado para manter 100% de compatibilidade retroativa.
 */

const HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
    'Accept': 'application/json'
};

const SYMBOL_REGEX = /^[A-Z0-9^.=_-]{1,16}$/;
const MAX_BATCH_SYMBOLS = 15;

async function fetchAssetQuote(symbol) {
    const sClean = symbol.toUpperCase().replace('.SA', '').trim();
    if (!SYMBOL_REGEX.test(sClean)) return null;
    
    // 1. Tenta Yahoo Finance (com sufixo .SA se for ativo brasileiro)
    try {
        const yahooSymbol = sClean.startsWith('^') ? sClean : `${sClean}.SA`;
        const yUrl = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(yahooSymbol)}?interval=1d&range=1d`;
        const res = await fetch(yUrl, { headers: HEADERS });
        
        if (res.ok) {
            const data = await res.json();
            const meta = data.chart?.result?.[0]?.meta;
            if (meta && typeof meta.regularMarketPrice === 'number') {
                const price = meta.regularMarketPrice;
                const prev = meta.chartPreviousClose || meta.previousClose || price;
                const diff = price - prev;
                const pct = prev ? Number(((diff / prev) * 100).toFixed(2)) : 0;
                
                return {
                    symbol: sClean,
                    name: meta.shortName || meta.longName || sClean,
                    company_name: meta.longName || meta.shortName || sClean,
                    price: Number(price.toFixed(2)),
                    change_percent: pct,
                    change_price: Number(diff.toFixed(2)),
                    volume: meta.regularMarketVolume || 0,
                    currency: meta.currency || 'BRL',
                    updated_at: new Date().toISOString()
                };
            }
        }
    } catch (e) {
        console.warn(`[hg.js] Yahoo falhou para ${sClean}:`, e.message);
    }

    // 2. Fallback: Brapi.dev
    try {
        const bUrl = `https://brapi.dev/api/quote/${encodeURIComponent(sClean)}`;
        const bRes = await fetch(bUrl, { headers: HEADERS });
        if (bRes.ok) {
            const bData = await bRes.json();
            const resItem = bData.results?.[0];
            if (resItem && typeof resItem.regularMarketPrice === 'number') {
                return {
                    symbol: sClean,
                    name: resItem.shortName || sClean,
                    company_name: resItem.longName || sClean,
                    price: Number(resItem.regularMarketPrice.toFixed(2)),
                    change_percent: Number((resItem.regularMarketChangePercent || 0).toFixed(2)),
                    change_price: Number((resItem.regularMarketChange || 0).toFixed(2)),
                    volume: resItem.regularMarketVolume || 0,
                    currency: resItem.currency || 'BRL',
                    updated_at: new Date().toISOString()
                };
            }
        }
    } catch (e) {
        console.warn(`[hg.js] Brapi falhou para ${sClean}:`, e.message);
    }

    return null;
}

module.exports = async (req, res) => {
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET,OPTIONS');
    res.setHeader('Content-Type', 'application/json');
    res.setHeader('Cache-Control', 's-maxage=180, stale-while-revalidate=360');

    if (req.method === 'OPTIONS') {
        return res.status(200).end();
    }

    const { symbol } = req.query;

    // Cenário 1: Busca de Ativo Específico ou em Lote (com sanitização e limite)
    if (symbol) {
        const symbolsList = String(symbol)
            .split(',')
            .map(s => s.trim().toUpperCase())
            .filter(s => SYMBOL_REGEX.test(s))
            .slice(0, MAX_BATCH_SYMBOLS);

        if (symbolsList.length === 0) {
            return res.status(400).json({ error: 'Parametro symbol invalido.' });
        }

        const results = {};

        await Promise.all(symbolsList.map(async (s) => {
            const quote = await fetchAssetQuote(s);
            if (quote) {
                results[s] = quote;
            } else {
                results[s] = { error: true, message: 'Ativo não encontrado' };
            }
        }));

        return res.status(200).json({
            by: 'trilha_zero_cost_proxy',
            valid_key: true,
            results: results
        });
    }

    // Cenário 2: Consulta Geral (Moedas AwesomeAPI + Ibovespa)
    try {
        const [awesomeRes, ibovQuote] = await Promise.allSettled([
            fetch('https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL', { headers: HEADERS }),
            fetchAssetQuote('^BVSP')
        ]);

        let currencies = {};
        if (awesomeRes.status === 'fulfilled' && awesomeRes.value.ok) {
            const aData = await awesomeRes.value.json();
            currencies = {
                source: 'BRL',
                USD: {
                    name: 'Dollar',
                    buy: Number(parseFloat(aData.USDBRL?.bid || 5.10).toFixed(4)),
                    sell: Number(parseFloat(aData.USDBRL?.ask || 5.11).toFixed(4)),
                    variation: Number(parseFloat(aData.USDBRL?.pctChange || 0).toFixed(3))
                },
                EUR: {
                    name: 'Euro',
                    buy: Number(parseFloat(aData.EURBRL?.bid || 5.90).toFixed(4)),
                    sell: Number(parseFloat(aData.EURBRL?.ask || 5.91).toFixed(4)),
                    variation: Number(parseFloat(aData.EURBRL?.pctChange || 0).toFixed(3))
                },
                BTC: {
                    name: 'Bitcoin',
                    buy: Number(parseFloat(aData.BTCBRL?.bid || 350000).toFixed(2)),
                    sell: Number(parseFloat(aData.BTCBRL?.ask || 350000).toFixed(2)),
                    variation: Number(parseFloat(aData.BTCBRL?.pctChange || 0).toFixed(2))
                }
            };
        }

        const stocks = {
            IBOVESPA: {
                name: 'BM&F BOVESPA',
                location: 'Sao Paulo, Brazil',
                points: ibovQuote.status === 'fulfilled' && ibovQuote.value ? ibovQuote.value.price : 168000.0,
                variation: ibovQuote.status === 'fulfilled' && ibovQuote.value ? ibovQuote.value.change_percent : 0.0
            }
        };

        // Busca Selic oficial no BCB (SGS 432) com fallback sincronizado (13,75% / 13,65%)
        let selicRate = 13.75;
        try {
            const bcbRes = await fetch(
                'https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json',
                { headers: HEADERS, signal: AbortSignal.timeout(3000) }
            );
            if (bcbRes.ok) {
                const bcbData = await bcbRes.json();
                const parsedSelic = parseFloat(bcbData?.[0]?.valor);
                if (!isNaN(parsedSelic) && parsedSelic > 0 && parsedSelic < 50) {
                    selicRate = parsedSelic;
                }
            }
        } catch (e) {
            console.warn('[hg.js] BCB SGS 432 indisponivel, usando fallback:', selicRate);
        }
        const cdiRate = Math.round(Math.max(0, selicRate - 0.10) * 100) / 100;

        return res.status(200).json({
            by: 'trilha_zero_cost_proxy',
            valid_key: true,
            results: {
                currencies,
                stocks,
                taxes: [
                    {
                        date: new Date().toISOString().split('T')[0],
                        cdi: cdiRate,
                        selic: selicRate,
                        daily_factor: 0.0
                    }
                ]
            }
        });
    } catch (err) {
        console.error('[hg.js error]:', err.message);
        return res.status(500).json({
            error: 'Falha ao processar dados de mercado',
            details: err.message
        });
    }
};
