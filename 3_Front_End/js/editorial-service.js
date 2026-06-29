/**
 * Editorial Service - Carrega o Editorial Hub (IA-Driven) no Simulador
 */

const EditorialService = {
    async loadFeed() {
        try {
            const editorialResponse = await fetch('https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1/editorial');
            if (editorialResponse.ok) {
                const editorialData = await editorialResponse.json();
                this.checkMarketStatus(editorialData);
                this.renderFeed(editorialData);
                this.checkDelayedData(editorialData);
            } else {
                throw new Error('JSON não encontrado');
            }

            const radarResponse = await fetch('https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1/radar');
            if (radarResponse.ok) {
                const radarData = await radarResponse.json();
                this.renderCalendar(radarData);
            }

        } catch (error) {
            console.warn('[Trilha dos Juros] Editorial Hub offline.', error);
            this.renderMarketClosedState();
        }
    },

    checkMarketStatus(data) {
        const now = new Date();
        const day = now.getDay(); // 0 = Domingo, 6 = Sábado
        const isWeekend = (day === 0 || day === 6);
        const container = document.getElementById('market-status-banner');
        
        if (!container) return;

        if (isWeekend) {
            container.innerHTML = `<div class="market-status weekend">Mercado fechado. Aproveite o fim de semana! Próxima abertura: Segunda-feira às 09:00.</div>`;
            container.style.display = 'block';
        }
    },

    checkDelayedData(data) {
        const now = new Date();
        const day = now.getDay();
        const isWeekend = (day === 0 || day === 6);
        
        if (!isWeekend) {
            const hour = now.getHours();
            const min = now.getMinutes();
            
            // Morning Call Delay (após 10h30)
            if (!data.morning && (hour > 10 || (hour === 10 && min >= 30))) {
                this.renderDelayWarning('call-morning');
                this.triggerSelfHealing('morning');
            }
            // Coffee Break: ⏸️ TURNO PAUSADO - verificação desativada temporariamente
            // Resumo do Dia Delay (após 19h30)
            if (!data.evening && (hour > 19 || (hour === 19 && min >= 30))) {
                this.renderDelayWarning('call-evening');
                this.triggerSelfHealing('evening');
            }
        }
    },

    async triggerSelfHealing(turn) {
        // ⏸️ Coffee Break pausado — self-healing ignorado para esse turno
        if (turn === 'coffee') return;
        
        const cacheKey = `healing_triggered_${turn}`;
        const lastTrigger = sessionStorage.getItem(cacheKey);
        const now = new Date().getTime();
        
        // Evita flood: só dispara 1 vez a cada 30 minutos por navegador
        if (lastTrigger && (now - lastTrigger < 30 * 60 * 1000)) {
            return;
        }
        
        sessionStorage.setItem(cacheKey, now);
        
        try {
            console.log(`[Self-Healing] Disparando contingência de prioridade máxima para o turno: ${turn}...`);
            await fetch(`/api/trigger-editorial?turn=${turn}`, { method: 'POST' });
        } catch (error) {
            console.error('[Self-Healing] Falha ao contatar a API da Vercel:', error);
        }
    },

    renderDelayWarning(containerId) {
        const el = document.getElementById(containerId);
        if (el) {
            el.innerHTML = `
                <div class="empty-state">
                    <i class="ph ph-warning-circle" style="color: var(--neon-red); font-size: 2.5rem; margin-bottom: 12px; display: block;"></i>
                    <p style="color: var(--text-light); font-weight: 500;">Atraso na comunicação com os servidores.</p>
                    <small style="color: var(--text-muted);">O Watchdog de contingência já foi acionado e os dados estão sendo reprocessados. Retorne em alguns minutos.</small>
                </div>`;
            el.style.display = 'block';
        }
    },

    renderMarketClosedState() {
        // ⏸️ Coffee Break pausado - removido da lista de fallback
        const cards = ['call-morning', 'call-evening'];
        cards.forEach(id => {
            const el = document.getElementById(id);
            if (el) {
                el.innerHTML = `
                    <div class="empty-state">
                        <i class="ph ph-moon"></i>
                        <p>Mercado fechado ou dados em atualização.</p>
                        <small>Acompanhe nosso radar de eventos para o próximo pregão.</small>
                    </div>`;
                el.style.display = id === 'call-morning' ? 'block' : 'none';
            }
        });
    },

    renderFeed(data) {
        if (!data) return;

        const isOldData = (dateStr) => {
            const today = new Date().toLocaleDateString('pt-BR');
            return dateStr !== today;
        };

        const applyBadge = (parent, date) => {
            if (isOldData(date)) {
                const badge = document.createElement('span');
                badge.className = 'last-trading-badge';
                badge.innerText = 'Último Pregão';
                parent.prepend(badge);
            }
        };

        // Helper para converter Markdown básico gerado pela IA (DeepSeek)
        const parseMarkdown = (text) => {
            if (!text) return '';
            let parsed = text;
            
            // Corrige negritos (**texto**)
            parsed = parsed.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
            
            // Corrige itálicos (*texto*)
            parsed = parsed.replace(/(?<!\*)\*(?!\*)(.*?)(?<!\*)\*(?!\*)/g, '<em>$1</em>');
            
            // Corrige quebras de linha para parágrafos
            parsed = parsed.split('\n\n').map(p => {
                if (p.trim() === '') return '';
                // Se o parágrafo parece um item de lista, adiciona margem
                if (p.trim().startsWith('- ') || p.trim().startsWith('• ')) {
                    return `<div style="margin-left: 1rem; margin-bottom: 0.8rem;">${p.replace(/\n/g, '<br>')}</div>`;
                }
                return `<p style="margin-bottom: 1rem; line-height: 1.6;">${p.replace(/\n/g, '<br>')}</p>`;
            }).join('');
            
            return parsed;
        };

        // Render sections logic
        ['morning', 'coffee', 'evening'].forEach(key => {
            if (data[key]) {
                const dateEl = document.getElementById(`${key}-date`);
                const titleEl = document.getElementById(`${key}-title`);
                const bodyEl = document.getElementById(`${key}-body`);
                
                if (dateEl) {
                    dateEl.innerHTML = `<i class="ph ph-calendar"></i> ${data[key].date}`;
                    applyBadge(dateEl.parentElement, data[key].date);
                }
                if (titleEl) titleEl.innerHTML = data[key].title;
                if (bodyEl) bodyEl.innerHTML = parseMarkdown(data[key].body);
            }
        });

        // Termo do dia
        if (data.daily_term) {
            const termTitle = document.getElementById('term-title');
            const termDef = document.getElementById('term-definition');
            const tipEl = document.getElementById('educational-tip');

            if (termTitle) termTitle.innerHTML = data.daily_term.term;
            if (termDef) termDef.innerHTML = data.daily_term.definition;
            
            if (tipEl) {
                tipEl.style.borderLeftColor = 'var(--neon-green)';
                tipEl.style.display = 'block';
            }
        }
    },

    renderCalendar(data) {
        if (!data || !data.events) return;

        const listContainer = document.getElementById('calendar-events-list');
        if (!listContainer) return;

        let html = `
            <div class="calendar-header-table">
                <span class="col-time">HORA</span>
                <span class="col-event">EVENTO</span>
                <span class="col-val">ATUAL</span>
                <span class="col-val">PROJ.</span>
                <span class="col-val">ANT.</span>
            </div>
        `;

        data.events.forEach(item => {
            const impactClass = `impact-${item.impact.toLowerCase()}`;
            html += `
                <div class="event-row ${impactClass}">
                    <span class="col-time">
                        <span style="display:flex; align-items:center; gap:4px;">${item.time || '--:--'} <span class="country-tag">${(item.country || '--').toUpperCase()}</span></span>
                        <small>${item.date}</small>
                    </span>
                    <span class="col-event">${item.event}</span>
                    <span class="col-val val-atual">${item.atual || '---'}</span>
                    <span class="col-val val-muted">${item.proj || '---'}</span>
                    <span class="col-val val-muted-more">${item.prev || '---'}</span>
                </div>
            `;
        });

        listContainer.innerHTML = html;
    }
};

window.switchCallTab = function(type) {
    // ⏸️ Coffee Break pausado — redireciona para Morning se acionado via cache
    if (type === 'coffee') type = 'morning';

    const btnM = document.getElementById('btn-tab-morning');
    const btnC = document.getElementById('btn-tab-coffee');
    const btnE = document.getElementById('btn-tab-evening');
    const artM = document.getElementById('call-morning');
    const artC = document.getElementById('call-coffee');
    const artE = document.getElementById('call-evening');

    const btns = [btnM, btnC, btnE];
    const arts = [artM, artC, artE];

    btns.forEach(b => {
        if(b) {
            b.classList.remove('active');
            b.style.background = 'transparent';
            b.style.color = 'var(--text-muted)';
        }
    });
    arts.forEach(a => { if(a) a.style.display = 'none'; });

    if (type === 'morning') {
        btnM.classList.add('active');
        btnM.style.background = 'var(--brand-blue)';
        btnM.style.color = 'white';
        artM.style.display = 'block';
    } else if (type === 'coffee') {
        btnC.classList.add('active');
        btnC.style.background = 'var(--brand-blue)';
        btnC.style.color = 'white';
        artC.style.display = 'block';
    } else {
        btnE.classList.add('active');
        btnE.style.background = 'var(--brand-blue)';
        btnE.style.color = 'white';
        artE.style.display = 'block';
    }
};

document.addEventListener('DOMContentLoaded', () => {
    EditorialService.loadFeed();
});
