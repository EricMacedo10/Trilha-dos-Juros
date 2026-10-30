/**
 * Letreiro Dinâmico de Mercado (Ticker)
 * Aquece a autoridade visual do site na mente do usuário.
 */

document.addEventListener('DOMContentLoaded', () => {

    const tickerContent = document.getElementById('ticker-content');

    // Dados Iniciais (Servindo como Fallback visual caso demore milissegundos a mais do backend)
    let marketData = [
        { symbol: "SELIC", value: "13,75%", status: "down" },
        { symbol: "CDI", value: "13,65%", status: "down" },
        { symbol: "IBOVESPA", value: "Aguardando...", status: "neutral" },
        { symbol: "DÓLAR", value: "Aguardando...", status: "neutral" },
        { symbol: "EURO", value: "Aguardando...", status: "neutral" },
        { symbol: "BITCOIN", value: "Aguardando...", status: "neutral" },
        { symbol: "PETR4", value: "Aguardando...", status: "neutral" },
        { symbol: "VALE3", value: "Aguardando...", status: "neutral" },
        { symbol: "ITUB4", value: "Aguardando...", status: "neutral" },
        { symbol: "IPCA (Focus)", value: "4.102%", status: "neutral" }
    ];

    // Função Pura para Atualizar um Node Específico Sem Quebrar a Animação
    function updateTickerNode(symbol, value, status) {
        // Encontra todas as instâncias (já que triplicamos o array pra animação infinita)
        const nodes = document.querySelectorAll(`[data-ticker-symbol="${symbol}"]`);
        
        let color = "#10b981"; // green
        let icon = "▲";
        if (status === "down") {
            color = "#ef4444"; // red
            icon = "▼";
        } else if (status === "neutral") {
            color = "#a1a1aa"; // gray
            icon = "■";
        }

        nodes.forEach(node => {
            node.style.color = color;
            node.innerHTML = `<strong style="color: #f8fafc;">${symbol}</strong> ${value} ${icon}`;
        });
    }

    function createTickerString(marketDataArray) {
        let htmlString = "";
        // Repetimos o array para garantir o fluxo contínuo do CSS Animation
        const fullArray = [...marketDataArray, ...marketDataArray, ...marketDataArray];

        fullArray.forEach(item => {
            let color = "#10b981"; // neon green
            let icon = "▲";

            if (item.status === "down") {
                color = "#ef4444"; // red
                icon = "▼";
            } else if (item.status === "neutral") {
                color = "#a1a1aa"; // gray
                icon = "■";
            }

            // Usamos data-ticker-symbol para rastrear as cópias geradas
            htmlString += `<span class="ticker-item" data-ticker-symbol="${item.symbol}" style="color: ${color};"><strong style="color: #f8fafc;">${item.symbol}</strong> ${item.value} ${icon}</span>`;
        });

        return htmlString;
    }

    // A injeção pesada acontece APENAS UMA VEZ no Boot
    if (tickerContent) {
        tickerContent.innerHTML = createTickerString(marketData);
    }

    async function updateMarketQuotes() {
        console.log('[Trilha dos Juros] Ticker sincronizando com MarketGlobalService...');

        // 1. Tentar obter dados centralizados (Com Cache de 10 min para Plano Member)
        let hgData = null;
        try {
            if (window.marketService) {
                hgData = await window.marketService.getMarketData();
            }
            
            if (hgData && hgData.results) {
                const results = hgData.results;
                
                // IBOVESPA com Fallback Inteligente
                if (results.stocks && results.stocks.IBOVESPA) {
                    const ibov = results.stocks.IBOVESPA;
                    if (typeof ibov.points === 'number' && ibov.points > 0) {
                        const points = ibov.points.toLocaleString('pt-BR', { maximumFractionDigits: 0 });
                        updateTickerNode("IBOVESPA", `${points} pts`, (ibov.variation || 0) >= 0 ? "up" : "down");
                        window._ibovUpdatedByHG = true;
                    } else {
                        window._ibovUpdatedByHG = false;
                        console.log('[Trilha dos Juros] Ibovespa nulo na HG, ativando fallback Yahoo...');
                    }
                }

                // Dólar
                if (results.currencies && results.currencies.USD) {
                    const usd = results.currencies.USD;
                    const price = typeof usd.buy === 'number' ? usd.buy.toFixed(2) : '0.00';
                    updateTickerNode("DÓLAR", `R$ ${price}`, (usd.variation || 0) >= 0 ? "up" : "down");
                }

                // Euro
                if (results.currencies && results.currencies.EUR) {
                    const eur = results.currencies.EUR;
                    const price = typeof eur.buy === 'number' ? eur.buy.toFixed(2) : '0.00';
                    updateTickerNode("EURO", `R$ ${price}`, (eur.variation || 0) >= 0 ? "up" : "down");
                }

                // Blue Chips e FIIs do Cache HG (PETR4, VALE3, ITUB4, etc.)
                if (results.fii_quotes) {
                    Object.keys(results.fii_quotes).forEach(ticker => {
                        const asset = results.fii_quotes[ticker];
                        const price = typeof asset.price === 'number' ? asset.price.toFixed(2) : '0.00';
                        const status = (asset.change_percent || 0) >= 0 ? "up" : "down";
                        updateTickerNode(ticker, `R$ ${price}`, status);
                    });
                }
            }
        } catch (e) {
            console.warn('[Trilha dos Juros] Falha ao sincronizar Ticker com Serviço Central:', e);
        }

        // 2. AwesomeAPI (Fallback para Moedas + Bitcoin)
        try {
            let cData = null;
            try {
                const currencyResponse = await fetch('https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-USD', { signal: AbortSignal.timeout(6000) });
                if (currencyResponse.ok) {
                    cData = await currencyResponse.json();
                }
            } catch (errDirect) {
                console.warn('[Ticker] AwesomeAPI direto indisponível, acionando proxy /api/hg...', errDirect);
            }

            // Fallback via proxy serverless /api/hg se a chamada direta for bloqueada por CSP/CORS
            if (!cData) {
                try {
                    const proxyRes = await fetch('/api/hg', { signal: AbortSignal.timeout(6000) });
                    if (proxyRes.ok) {
                        const proxyData = await proxyRes.json();
                        if (proxyData?.results?.currencies) {
                            const cur = proxyData.results.currencies;
                            if (cur.EUR && (!hgData || !hgData.results?.currencies?.EUR)) {
                                const status = (cur.EUR.variation || 0) >= 0 ? "up" : "down";
                                updateTickerNode("EURO", `R$ ${Number(cur.EUR.buy).toFixed(2)}`, status);
                            }
                            if (cur.BTC) {
                                const status = (cur.BTC.variation || 0) >= 0 ? "up" : "down";
                                updateTickerNode("BITCOIN", `R$ ${Number(cur.BTC.buy).toLocaleString('pt-BR', { maximumFractionDigits: 0 })}`, status);
                            }
                        }
                    }
                } catch (eProxy) {
                    console.warn('[Ticker] Proxy /api/hg falhou.', eProxy);
                }
            }

            if (cData) {
                if (!hgData || !hgData.results?.currencies?.USD) {
                    if (cData.USDBRL && cData.USDBRL.bid) {
                        const status = parseFloat(cData.USDBRL.pctChange) >= 0 ? "up" : "down";
                        updateTickerNode("DÓLAR", `R$ ${parseFloat(cData.USDBRL.bid).toFixed(2)}`, status);
                    }
                }
                
                if (!hgData || !hgData.results?.currencies?.EUR) {
                    if (cData.EURBRL && cData.EURBRL.bid) {
                        const status = parseFloat(cData.EURBRL.pctChange) >= 0 ? "up" : "down";
                        updateTickerNode("EURO", `R$ ${parseFloat(cData.EURBRL.bid).toFixed(2)}`, status);
                    }
                }

                if (cData.BTCUSD && cData.BTCUSD.bid) {
                    const status = parseFloat(cData.BTCUSD.pctChange) >= 0 ? "up" : "down";
                    updateTickerNode("BITCOIN", `$ ${parseFloat(cData.BTCUSD.bid).toLocaleString('en-US', { maximumFractionDigits: 0 })}`, status);
                }
            }
        } catch (e) {
            console.warn('[Trilha dos Juros] AwesomeAPI falhou.', e);
        }

        // 3. Yahoo Finance via Vercel Serverless Function (Para Ações Individuais)
        try {
            const isLocal = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1';
            
            const assetsToFetch = ['PETR4.SA', 'VALE3.SA', 'ITUB4.SA'];
            // IBOVESPA já foi via HG, mas se HG falhar, Yahoo pega
            if (!hgData || !hgData.results.stocks.IBOVESPA) assetsToFetch.push('%5EBVSP');

            if (isLocal) {
                console.log('[Trilha dos Juros] Ambiente local detectado. Pulando chamadas para /api/yahoo (disponível apenas após deploy).');
                return;
            }

            const promessas = assetsToFetch.map(async (sym) => {
                // Fallback: Se for Ibovespa e já tiver sido atualizado corretamente pela HG, ignoramos o Yahoo
                if (sym === '^BVSP' && window._ibovUpdatedByHG) return;
                
                const urlBackend = `/api/yahoo?symbol=${sym}`;
                try {
                    const res = await fetch(urlBackend, { signal: AbortSignal.timeout(5000) });
                    if(res.ok) {
                        const data = await res.json();
                        if (data?.chart?.result?.[0]?.meta) {
                            const meta = data.chart.result[0].meta;
                            const internalSym = sym === '%5EBVSP' ? 'IBOVESPA' : sym.replace('.SA', '');
                            
                            if (meta.regularMarketPrice) {
                                const status = meta.regularMarketPrice >= (meta.previousClose || meta.chartPreviousClose) ? "up" : "down";
                                let valStr = `R$ ${meta.regularMarketPrice.toFixed(2)}`;
                                if (internalSym === 'IBOVESPA') {
                                    valStr = `${meta.regularMarketPrice.toLocaleString('pt-BR', { maximumFractionDigits: 0 })} pts`;
                                }
                                updateTickerNode(internalSym, valStr, status);
                            }
                        }
                    }
                } catch(e) { /* skip */ }
            });
            await Promise.allSettled(promessas);
        } catch(e) { /* master skip */ }
    }

    updateMarketQuotes();
    setInterval(updateMarketQuotes, 300000); // Atualiza a cada 5 minutos

    // Escuta a API Real do BCB vinda do calculator.js
    document.addEventListener('ratesLoaded', (e) => {
        const taxasReais = e.detail;

        if (taxasReais.selic) {
            const selicStatus = taxasReais.selic <= 13.75 ? "down" : "neutral";
            updateTickerNode("SELIC", `${taxasReais.selic.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}%`, selicStatus);
        }
        if (taxasReais.cdi) {
            const cdiStatus = taxasReais.cdi <= 13.65 ? "down" : "neutral";
            updateTickerNode("CDI", `${taxasReais.cdi.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}%`, cdiStatus);
        }
        if (taxasReais.ipcaProjetado) {
            updateTickerNode("IPCA (Focus)", `${taxasReais.ipcaProjetado.toLocaleString('pt-BR', { minimumFractionDigits: 3, maximumFractionDigits: 3 })}%`, "neutral");
        }
    });

});
