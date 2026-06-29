class MarketGlobalService {
    constructor() {
        this.cacheKey = 'hg_market_cache';
        this.cacheTimeKey = 'hg_market_cache_time';
        this.cacheDuration = 10 * 60 * 1000; // 10 minutos em ms
        
        // Lista dos 15 FIIs mais conhecidos/liquidos (Top IFIX)
        this.topTickers = 'MXRF11,HGLG11,KNCR11,XPLG11,VISC11,BTLG11,XPML11,KNRI11,IRDM11,RECT11,VINO11,GALG11,MCCI11,VGIR11,VRTA11';
        this.fiiData = [];

        // Contêineres
        this.currencyContainer = document.getElementById('market-global-list');
        this.stocksContainer = document.getElementById('stock-indices-list');
        this.viewCurrencies = document.getElementById('market-view-currencies');
        this.viewStocks = document.getElementById('market-view-stocks');
        this.viewFiis = document.getElementById('market-view-fiis');

        this.init();
    }

    async init() {
        if (this.viewFiis) {
            this.viewFiis.innerHTML = '<tr><td colspan="4" style="padding: 2rem; text-align: center; color: var(--text-muted);"><i class="ph ph-circle-notch ph-spin"></i> Sincronizando ativos...</td></tr>';
        }

        try {
            // 1. Dados Globais (Moedas/Bolsas) - 1 crédito
            const globalData = await this.getMarketData();
            if (globalData && globalData.results) {
                this.renderGlobal(globalData.results);
            }

            // 2. FIIs Individuais (Para contornar o limite de 1 por req)
            const initialTickers = ['MXRF11', 'HGLG11', 'XPML11', 'BTLG11', 'KNCR11'];
            this.fiiData = [];
            
            if (this.viewFiis) this.viewFiis.innerHTML = ''; // Limpa o loader

            for (const ticker of initialTickers) {
                try {
                    // Tenta primeiro o dado que veio no hg.json (via GitHub Action)
                    if (globalData && globalData.results && globalData.results.fii_quotes && globalData.results.fii_quotes[ticker]) {
                        console.log(`[Market Service] Usando cotação estática consolidada para ${ticker}`);
                        this.fiiData.push(globalData.results.fii_quotes[ticker]);
                        this.renderFiis(this.fiiData);
                        continue;
                    }

                    // Fallback para fetch individual
                    const data = await this.getBatchAssets(ticker);
                    if (data && data.results && data.results[ticker]) {
                        this.fiiData.push(data.results[ticker]);
                        this.renderFiis(this.fiiData);
                    }
                } catch (e) { console.warn(`Erro ao carregar ${ticker}`); }
            }

        } catch (error) {
            console.error('[Market Service] Erro crítico no init:', error);
        }
    }

    async getMarketData() {
        const now = Date.now();
        const cachedData = sessionStorage.getItem(this.cacheKey);
        const cachedTime = sessionStorage.getItem(this.cacheTimeKey);

        if (cachedData && cachedTime && (now - cachedTime < this.cacheDuration)) {
            return JSON.parse(cachedData);
        }

        try {
            const response = await fetch('https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1/market');
            if (!response.ok) throw new Error('API offline');
            const data = await response.json();
            
            if (data.results && data.valid_key !== false) {
                sessionStorage.setItem(this.cacheKey, JSON.stringify(data));
                sessionStorage.setItem(this.cacheTimeKey, now.toString());
                return data;
            } else {
                throw new Error('API key limit or invalid');
            }
        } catch (error) {
            console.warn('[Market Service] Fallback para hg.json estático:', error.message);
            try {
                const responseStatic = await fetch('./hg.json?v=' + Date.now());
                const dataStatic = await responseStatic.json();
                return dataStatic;
            } catch (e) {
                return cachedData ? JSON.parse(cachedData) : null;
            }
        }
    }

    async getBatchAssets(symbols) {
        try {
            const response = await fetch(`/api/hg?symbol=${symbols}`);
            return await response.json();
        } catch (error) {
            console.error('[Market Service] Erro ao buscar batch:', error);
            return null;
        }
    }

    async searchAsset() {
        const input = document.getElementById('asset-search-input');
        const symbol = input.value.trim().toUpperCase();
        if (!symbol) return;
        
        const exists = this.fiiData.find(f => f.symbol === symbol);
        if (exists) {
            input.value = '';
            alert(`O ativo ${symbol} já está na lista!`);
            return;
        }

        try {
            const btn = document.querySelector('.search-asset-box button');
            btn.innerHTML = '<i class="ph ph-circle-notch ph-spin"></i>';
            
            const response = await fetch(`/api/hg?symbol=${symbol}`);
            const data = await response.json();
            
            if (data && data.results && data.results[symbol]) {
                const asset = data.results[symbol];
                if (asset.error) throw new Error('Ativo não encontrado');
                this.fiiData.unshift(asset);
                this.renderFiis(this.fiiData);
                input.value = '';
            } else {
                alert('Ativo não encontrado na B3.');
            }
        } catch (error) {
            alert('Erro ao buscar ativo.');
        } finally {
            document.querySelector('.search-asset-box button').innerHTML = '<i class="ph ph-magnifying-glass"></i>';
        }
    }

    renderGlobal(results) {
        if (results.currencies) {
            this.renderCurrencies(results.currencies, this.currencyContainer);
            this.renderCurrencies(results.currencies, this.viewCurrencies, true);
        }
        if (results.stocks) {
            this.renderStocks(results.stocks, this.stocksContainer);
            this.renderStocks(results.stocks, this.viewStocks, true);
        }
    }

    renderCurrencies(currencies, container, isFullView = false) {
        if (!container) return;
        const targets = isFullView ? ['USD', 'EUR', 'GBP', 'ARS', 'BTC'] : ['USD', 'EUR', 'GBP'];
        
        container.innerHTML = targets.map(key => {
            const coin = currencies[key];
            const id = `coin-${key.toLowerCase()}`;
            
            // Blindagem Sênior: Tratamento de nulos com fallback (ADR-028)
            let buyPrice = '---';
            let variation = '0.00%';
            let isUp = true;

            if (coin && typeof coin.buy === 'number' && coin.buy > 0) {
                buyPrice = coin.buy.toFixed(2);
                variation = (coin.variation || 0).toFixed(2);
                isUp = (coin.variation || 0) >= 0;
            } else {
                // Dispara busca de redundância para moedas via AwesomeAPI (Gratuita e sem chave)
                this.fetchCurrencyFallback(key, id);
            }

            return `
                <div class="market-item" style="display: flex; align-items: center; justify-content: space-between; padding: 0.8rem; background: rgba(255,255,255,0.03); border-radius: 10px; border: 1px solid rgba(255,255,255,0.05);">
                    <div style="display: flex; align-items: center; gap: 0.75rem;">
                        <div style="font-weight: 700; color: var(--brand-blue);">${key}</div>
                        <span style="font-size: 0.85rem; color: var(--text-main);">${coin?.name || '---'}</span>
                    </div>
                    <div style="text-align: right;" id="${id}">
                        <div style="font-weight: 700;">R$ ${buyPrice}</div>
                        <div style="font-size: 0.7rem; color: ${isUp ? '#10b981' : '#ef4444'};">
                            ${isUp ? '▲' : '▼'} ${variation}%
                        </div>
                    </div>
                </div>
            `;
        }).join('');
    }

    renderStocks(stocks, container, isFullView = false) {
        if (!container) return;
        const targets = isFullView ? ['IBOVESPA', 'IFIX', 'NASDAQ', 'DOWJONES', 'NIKKEI'] : ['IBOVESPA', 'IFIX'];

        container.innerHTML = targets.map((key, index) => {
            const stock = stocks[key];
            const id = key.toLowerCase().replace(/\s+/g, '-');

            let pointsDisplay = '--- pts';
            let variationDisplay = typeof stock?.variation === 'number' ? `${stock.variation.toFixed(2)}%` : '0.00%';
            let colorClass = (stock?.variation || 0) >= 0 ? 'up' : 'down';

            if (stock && typeof stock.points === 'number' && stock.points > 0) {
                pointsDisplay = `${stock.points.toLocaleString('pt-BR')} pts`;
            } else {
                this.fetchStockFallback(key, id);
            }

            return `
                <div class="market-item" style="display: flex; align-items: center; justify-content: space-between; padding: 0.8rem; background: rgba(255,255,255,0.03); border-radius: 10px; border: 1px solid rgba(255,255,255,0.05);">
                    <div style="display: flex; align-items: center; gap: 0.75rem;">
                        <div style="font-weight: 700; color: #8b5cf6;">${key.substring(0,4)}</div>
                        <span style="font-size: 0.85rem; color: var(--text-main);">${stock?.name || '---'}</span>
                    </div>
                    <div style="text-align: right;" id="val-${id}">
                        <div style="font-weight: 700;">${pointsDisplay}</div>
                        <div style="font-size: 0.7rem; color: ${colorClass === 'up' ? '#10b981' : '#ef4444'};" id="var-${id}">
                            ${colorClass === 'up' ? '▲' : '▼'} ${variationDisplay}
                        </div>
                    </div>
                </div>
            `;
        }).join('');
    }

    renderFiis(assets) {
        if (!this.viewFiis) return;
        this.viewFiis.innerHTML = assets.map(f => {
            const price = typeof f.price === 'number' ? f.price.toFixed(2) : '0.00';
            const change = typeof f.change_percent === 'number' ? f.change_percent.toFixed(2) : '0.00';
            const isUp = (f.change_percent || 0) >= 0;

            return `
                <tr>
                    <td style="font-weight: 700; color: var(--neon-green);">${f.symbol}</td>
                    <td style="text-align: left; font-size: 0.8rem;">${f.name || f.company_name || '---'}</td>
                    <td style="font-weight: 600;">R$ ${price}</td>
                    <td style="color: ${isUp ? '#10b981' : '#ef4444'}; font-weight: 600;">
                        ${isUp ? '▲' : '▼'} ${change}%
                    </td>
                </tr>
            `;
        }).join('');
    }

    async fetchCurrencyFallback(key, elementId) {
        if (key === 'BTC') {
            // Para BTC usamos o Yahoo que já temos mapeado no outro fallback
            return this.fetchStockFallback('BTC-USD', elementId); // Ajuste simples
        }

        try {
            const response = await fetch(`https://economia.awesomeapi.com.br/last/${key}-BRL`);
            const data = await response.json();
            const pair = `${key}BRL`;
            
            if (data && data[pair]) {
                const price = parseFloat(data[pair].bid);
                const variation = parseFloat(data[pair].pctChange);
                const isUp = variation >= 0;

                const valEl = document.getElementById(elementId);
                if (valEl) {
                    valEl.innerHTML = `
                        <div style="font-weight: 700;">R$ ${price.toFixed(2)}</div>
                        <div style="font-size: 0.7rem; color: ${isUp ? '#10b981' : '#ef4444'};">
                            ${isUp ? '▲' : '▼'} ${variation.toFixed(2)}%
                        </div>
                    `;
                }
            }
        } catch (e) {
            console.warn(`[Market Service] Falha no fallback AwesomeAPI para ${key}`);
        }
    }

    async fetchStockFallback(key, elementId) {
        const mapping = { 
            'IBOVESPA': '^BVSP', 
            'NASDAQ': '^IXIC', 
            'DOWJONES': '^DJI', 
            'NIKKEI': '^N225',
            'BTC-USD': 'BTC-USD'
        };
        const symbol = mapping[key];
        if (!symbol) return;

        try {
            const response = await fetch(`/api/yahoo?symbol=${symbol}`);
            const data = await response.json();
            if (data && data.meta && data.meta.regularMarketPrice) {
                const price = data.meta.regularMarketPrice;
                const variation = data.meta.regularMarketChangePercent || 0;
                const isUp = variation >= 0;
                const valEl = document.getElementById(`val-${elementId}`);
                if (valEl) {
                    valEl.innerHTML = `
                        <div style="font-weight: 700;">${price.toLocaleString('pt-BR')} pts</div>
                        <div style="font-size: 0.7rem; color: ${isUp ? '#10b981' : '#ef4444'};">
                            ${isUp ? '▲' : '▼'} ${variation.toFixed(2)}%
                        </div>
                    `;
                }
            }
        } catch (e) {
            console.warn(`[Market Service] Falha no fallback Yahoo para ${key}`);
        }
    }
}

window.marketService = new MarketGlobalService();
