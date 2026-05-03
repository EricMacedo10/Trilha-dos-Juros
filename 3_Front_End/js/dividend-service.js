/**
 * DividendService - Gerenciador da Agenda de Proventos
 * Padrão Sênior: Nuclear Safety & UI Premium
 */
class DividendService {
    constructor() {
        this.tableBody = document.getElementById('dividend-table-body');
        this.updateLabel = document.getElementById('dividend-last-update');
        this.dataUrl = 'dividend_data.json';
        this.init();
    }

    async init() {
        try {
            const data = await this.fetchData();
            if (data && data.items) {
                this.render(data);
            } else {
                this.renderError("Nenhum dividendo encontrado no momento.");
            }
        } catch (error) {
            console.error('[Dividendos] Erro ao inicializar:', error);
            this.renderError("Falha ao carregar dados. Tente novamente mais tarde.");
        }
    }

    async fetchData() {
        try {
            // Cache busting v34 conforme ADR-021
            const response = await fetch(`${this.dataUrl}?v=${Date.now()}`);
            if (!response.ok) throw new Error('Falha na rede');
            return await response.json();
        } catch (error) {
            console.warn('[Dividendos] Fallback para dados locais falhou:', error);
            return null;
        }
    }

    render(data) {
        if (!this.tableBody) return;

        this.updateLabel.textContent = `Atualizado em: ${data.last_update || 'Hoje'}`;
        this.tableBody.innerHTML = '';

        data.items.forEach(item => {
            const row = document.createElement('tr');
            row.className = 'dividend-row';
            row.style.background = 'rgba(255, 255, 255, 0.02)';
            row.style.transition = 'all 0.2s ease';
            
            const cleanValor = item.valor.replace(/\s+/g, ' ');
            const tipoClass = item.tipo.includes('JCP') ? 'rf' : 'macro';
            
            row.innerHTML = `
                <td style="padding: 15px; border-radius: 8px 0 0 8px;">
                    <div style="display: flex; align-items: center; gap: 10px;">
                        <span class="ticker-badge">${item.ticker}</span>
                    </div>
                </td>
                <td style="padding: 15px; color: var(--text-main); font-size: 0.85rem;">${item.empresa}</td>
                <td style="padding: 15px; color: var(--neon-green); font-weight: 600; font-size: 0.85rem;">${item.data_com}</td>
                <td style="padding: 15px; color: var(--text-muted); font-size: 0.85rem;">${item.pagamento}</td>
                <td style="padding: 15px;">
                    <span class="news-card-tag ${tipoClass}" style="font-size: 0.65rem; padding: 2px 6px; border-radius: 4px;">${item.tipo}</span>
                </td>
                <td style="padding: 15px; text-align: right; border-radius: 0 8px 8px 0;">
                    <strong class="neon-text glow" style="font-size: 1rem;">${cleanValor}</strong>
                </td>
            `;

            // Hover effect inline for quick implementation
            row.onmouseenter = () => { row.style.background = 'rgba(255, 255, 255, 0.05)'; row.style.transform = 'scale(1.01)'; };
            row.onmouseleave = () => { row.style.background = 'rgba(255, 255, 255, 0.02)'; row.style.transform = 'scale(1)'; };

            this.tableBody.appendChild(row);
        });
    }

    renderError(msg) {
        if (!this.tableBody) return;
        this.tableBody.innerHTML = `
            <tr>
                <td colspan="6" style="text-align: center; padding: 3rem; color: var(--text-muted);">
                    <i class="ph ph-warning-circle" style="font-size: 2rem; margin-bottom: 0.5rem; display: block; color: #ef4444;"></i>
                    ${msg}
                </td>
            </tr>
        `;
    }
}

// Auto-instanciação
window.dividendService = new DividendService();
