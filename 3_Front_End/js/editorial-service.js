/**
 * Editorial Service v2.0 — Arquitetura Resiliente e Definitiva
 *
 * Correções implementadas:
 *  1. Editorial e Radar agora são chamadas INDEPENDENTES e paralelas (Promise.allSettled).
 *     Um erro em um NÃO afeta o outro.
 *  2. Tratamento explícito de resposta vazia {} do /editorial:
 *     renderiza o estado correto ("Preparando o Morning Call...") ao invés de travar em "Sincronizando".
 *  3. Radar: erro 404 ou falha de rede agora renderiza mensagem clara no calendário.
 *  4. Suporte ao campo is_fallback do api_handler v2.0:
 *     quando os dados são de D-1, a badge "Último Pregão" é aplicada via API.
 *  5. Função loadFeed refatorada: separação clara de responsabilidades e logs de diagnóstico.
 */

const EditorialService = {

    API_BASE: 'https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1',

    async loadFeed() {
        // Executa as duas chamadas de API em paralelo e de forma INDEPENDENTE.
        // Um erro em uma não cancela a outra (Promise.allSettled vs Promise.all).
        const [editorialResult, radarResult] = await Promise.allSettled([
            this._fetchEditorial(),
            this._fetchRadar(),
        ]);

        // --- Processa Editorial ---
        if (editorialResult.status === 'fulfilled') {
            const data = editorialResult.value;
            this.checkMarketStatus(data);
            this.renderFeed(data);
            this.checkDelayedData(data);
        } else {
            console.error('[Trilha] Editorial Hub offline:', editorialResult.reason);
            this.renderMarketClosedState();
        }

        // --- Processa Radar ---
        if (radarResult.status === 'fulfilled') {
            this.renderCalendar(radarResult.value);
        } else {
            console.warn('[Trilha] Radar de Eventos offline:', radarResult.reason);
            this.renderCalendarError();
        }
    },

    async _fetchEditorial() {
        const resp = await fetch(`${this.API_BASE}/editorial`);
        if (!resp.ok) {
            throw new Error(`Editorial API retornou status ${resp.status}`);
        }
        const data = await resp.json();
        // Se a API retornar {} (motores ainda não rodaram), trata como "sem dados"
        // para que o renderFeed possa exibir a mensagem de espera corretamente.
        return data;
    },

    async _fetchRadar() {
        const resp = await fetch(`${this.API_BASE}/radar`);
        if (!resp.ok) {
            throw new Error(`Radar API retornou status ${resp.status}`);
        }
        return await resp.json();
    },

    checkMarketStatus(data) {
        const now = new Date();
        const day = now.getDay(); // 0=Dom, 6=Sab
        const container = document.getElementById('market-status-banner');
        if (!container) return;

        if (day === 0 || day === 6) {
            container.innerHTML = `<div class="market-status weekend">Mercado fechado. Aproveite o fim de semana! Próxima abertura: Segunda-feira às 09:00.</div>`;
            container.style.display = 'block';
        }
    },

    checkDelayedData(data) {
        const now = new Date();
        const day = now.getDay();
        if (day === 0 || day === 6) return; // Fim de semana: sem alertas de atraso

        const hour = now.getHours();
        const min  = now.getMinutes();
        const time = hour + min / 60;

        // Só avisa de atraso se já passou da janela esperada E o turno não está em fallback
        // (se está em fallback do D-1, é dado esperado — não é atraso)
        if (!data.morning && !data.is_fallback && time >= 10.5) {
            this.renderDelayWarning('call-morning');
            this.triggerSelfHealing('morning');
        }
        if (!data.coffee && !data.is_fallback && time >= 13.5) {
            this.renderDelayWarning('call-coffee');
            this.triggerSelfHealing('coffee');
        }
        if (!data.evening && !data.is_fallback && time >= 19.5) {
            this.renderDelayWarning('call-evening');
            this.triggerSelfHealing('evening');
        }
    },

    async triggerSelfHealing(turn) {
        const cacheKey = `healing_triggered_${turn}`;
        const lastTrigger = sessionStorage.getItem(cacheKey);
        const now = Date.now();

        // Evita flood: só dispara 1 vez a cada 30 minutos por sessão
        if (lastTrigger && (now - Number(lastTrigger) < 30 * 60 * 1000)) return;

        sessionStorage.setItem(cacheKey, now);
        try {
            console.log(`[Self-Healing] Disparando contingência para turno: ${turn}`);
            await fetch(`/api/trigger-editorial?turn=${turn}`, { method: 'POST' });
        } catch (err) {
            console.error('[Self-Healing] Falha ao contatar API Vercel:', err);
        }
    },

    renderDelayWarning(containerId) {
        const el = document.getElementById(containerId);
        if (!el) return;
        el.innerHTML = `
            <div class="empty-state">
                <i class="ph ph-warning-circle" style="color: var(--neon-red); font-size: 2.5rem; margin-bottom: 12px; display: block;"></i>
                <p style="color: var(--text-light); font-weight: 500;">Atraso na comunicação com os servidores.</p>
                <small style="color: var(--text-muted);">O Watchdog de contingência já foi acionado. Retorne em alguns minutos.</small>
            </div>`;
        el.style.display = 'block';
    },

    renderMarketClosedState() {
        const cards = ['call-morning', 'call-coffee', 'call-evening'];
        cards.forEach(id => {
            const el = document.getElementById(id);
            if (!el) return;
            el.innerHTML = `
                <div class="empty-state">
                    <i class="ph ph-moon"></i>
                    <p>Mercado fechado ou dados em atualização.</p>
                    <small>Acompanhe nosso radar de eventos para o próximo pregão.</small>
                </div>`;
            el.style.display = id === 'call-morning' ? 'block' : 'none';
        });
    },

    /**
     * Renderiza o estado "aguardando motor" para um turno específico.
     * Exibido quando a API retornou {} (motores ainda não rodaram hoje)
     * e ainda estamos dentro da janela normal de geração.
     */
    renderAwaitingState(turn, label, scheduleTime) {
        const articleId = `call-${turn}`;
        const bodyId    = `${turn}-body`;
        const titleEl   = document.getElementById(`${turn}-title`);
        const bodyEl    = document.getElementById(bodyId);

        if (titleEl) titleEl.innerHTML = `<span style="color: var(--text-muted); font-weight: 400;">${label} em preparação...</span>`;
        if (bodyEl) {
            bodyEl.innerHTML = `
                <div class="empty-state" style="padding: 2rem 0;">
                    <i class="ph ph-clock" style="font-size: 2.2rem; color: var(--brand-blue); margin-bottom: 12px; display: block;"></i>
                    <p style="color: var(--text-light); font-weight: 500;">Preparando o ${label}</p>
                    <small style="color: var(--text-muted);">Disponível a partir das ${scheduleTime}h. O motor editorial está sendo acionado.</small>
                </div>`;
        }
    },

    renderFeed(data) {
        if (!data) {
            this.renderMarketClosedState();
            return;
        }

        // Helper: detecta se a data string é anterior à data de hoje (pt-BR)
        const isOldDate = (dateStr) => {
            if (!dateStr) return false;
            const todayStr = new Date().toLocaleDateString('pt-BR');
            // O campo date pode vir como "02/07/2026 • 08:30h" — extraímos apenas a data
            const dateOnly = (dateStr.split(' ')[0] || '').trim();
            return dateOnly && dateOnly !== todayStr;
        };

        // Helper: aplica badge "Último Pregão" ao container pai da data
        const applyOldDataBadge = (parentEl, dateStr, isFallbackFlag) => {
            if (!parentEl) return;
            // Remove badge anterior se existir (evita duplicação em re-renders)
            const existingBadge = parentEl.querySelector('.last-trading-badge');
            if (existingBadge) existingBadge.remove();

            if (isFallbackFlag || isOldDate(dateStr)) {
                const badge = document.createElement('span');
                badge.className = 'last-trading-badge';
                badge.innerText = 'Último Pregão';
                parentEl.prepend(badge);
            }
        };

        // Helper: converte Markdown básico gerado pela IA para HTML
        const parseMarkdown = (text) => {
            if (!text) return '';
            let parsed = text;
            parsed = parsed.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
            parsed = parsed.replace(/(?<!\*)\*(?!\*)(.*?)(?<!\*)\*(?!\*)/g, '<em>$1</em>');
            parsed = parsed.split('\n\n').map(p => {
                if (!p.trim()) return '';
                if (p.trim().startsWith('- ') || p.trim().startsWith('• ')) {
                    return `<div style="margin-left: 1rem; margin-bottom: 0.8rem;">${p.replace(/\n/g, '<br>')}</div>`;
                }
                return `<p style="margin-bottom: 1rem; line-height: 1.6;">${p.replace(/\n/g, '<br>')}</p>`;
            }).join('');
            return parsed;
        };

        // Configuração dos turnos: label e horário esperado
        const TURN_CONFIG = {
            morning: { label: 'Morning Call',   time: '08:30' },
            coffee:  { label: 'Coffee Break',   time: '12:47' },
            evening: { label: 'Resumo do Dia',  time: '17:05' },
        };

        // Renderiza cada turno
        ['morning', 'coffee', 'evening'].forEach(key => {
            const dateEl  = document.getElementById(`${key}-date`);
            const titleEl = document.getElementById(`${key}-title`);
            const bodyEl  = document.getElementById(`${key}-body`);
            const config  = TURN_CONFIG[key];

            if (data[key] && data[key].title && data[key].body) {
                // Turno disponível — renderiza conteúdo
                const isFallback = data[key].is_fallback || false;
                const dateDisplay = data[key].date || '';

                if (dateEl) {
                    dateEl.innerHTML = `<i class="ph ph-calendar"></i> ${dateDisplay}`;
                    applyOldDataBadge(dateEl.parentElement, dateDisplay, isFallback);
                }
                if (titleEl) titleEl.innerHTML = data[key].title;
                if (bodyEl)  bodyEl.innerHTML  = parseMarkdown(data[key].body);

            } else {
                // Turno ausente: mostra estado de espera elegante ao invés de "Sincronizando..."
                this.renderAwaitingState(key, config.label, config.time);
                if (dateEl) dateEl.innerHTML = `<i class="ph ph-calendar"></i> Aguardando...`;
            }
        });

        // Termo do Dia
        if (data.daily_term && data.daily_term.term) {
            const termTitle = document.getElementById('term-title');
            const termDef   = document.getElementById('term-definition');
            const tipEl     = document.getElementById('educational-tip');
            if (termTitle) termTitle.innerHTML = data.daily_term.term;
            if (termDef)   termDef.innerHTML   = data.daily_term.definition;
            if (tipEl) {
                tipEl.style.borderLeftColor = 'var(--neon-green)';
                tipEl.style.display = 'block';
            }
        }
    },

    renderCalendarError() {
        const listContainer = document.getElementById('calendar-events-list');
        if (!listContainer) return;
        listContainer.innerHTML = `
            <div style="padding: 2rem; text-align: center; color: var(--text-muted);">
                <i class="ph ph-cloud-slash" style="font-size: 2rem; display: block; margin-bottom: 8px;"></i>
                <small>Radar indisponível no momento. Retorne em alguns minutos.</small>
            </div>`;
    },

    renderCalendar(data) {
        const listContainer = document.getElementById('calendar-events-list');
        if (!listContainer) return;

        if (!data || !data.events || data.events.length === 0) {
            this.renderCalendarError();
            return;
        }

        // Badge de fallback no topo do calendário
        const isFallback = data.is_fallback || false;
        const fallbackBadge = isFallback
            ? `<div style="padding: 0.4rem 0.8rem; margin-bottom: 0.5rem; background: rgba(251,191,36,0.1); border: 1px solid rgba(251,191,36,0.3); border-radius: 6px; font-size: 0.72rem; color: #fbbf24; text-align:center;">
                   <i class="ph ph-clock-counter-clockwise"></i> Agenda do último pregão
               </div>`
            : '';

        let html = fallbackBadge + `
            <div class="calendar-header-table">
                <span class="col-time">HORA</span>
                <span class="col-event">EVENTO</span>
                <span class="col-val">ATUAL</span>
                <span class="col-val">PROJ.</span>
                <span class="col-val">ANT.</span>
            </div>
        `;

        data.events.forEach(item => {
            const impact      = (item.impact || 'medium').toLowerCase();
            const impactClass = `impact-${impact}`;
            const country     = (item.country || '--').toUpperCase();
            html += `
                <div class="event-row ${impactClass}">
                    <span class="col-time">
                        <span style="display:flex; align-items:center; gap:4px;">${item.time || '--:--'} <span class="country-tag">${country}</span></span>
                        <small>${item.date || ''}</small>
                    </span>
                    <span class="col-event">${item.event || '---'}</span>
                    <span class="col-val val-atual">${item.atual || '---'}</span>
                    <span class="col-val val-muted">${item.proj  || '---'}</span>
                    <span class="col-val val-muted-more">${item.prev  || '---'}</span>
                </div>
            `;
        });

        listContainer.innerHTML = html;
    },
};

// =============================================================================
// CONTROLE DE ABAS (Morning / Coffee / Evening)
// =============================================================================

window.switchCallTab = function(type) {
    const tabs = {
        morning: { btn: 'btn-tab-morning', art: 'call-morning' },
        coffee:  { btn: 'btn-tab-coffee',  art: 'call-coffee'  },
        evening: { btn: 'btn-tab-evening', art: 'call-evening' },
    };

    // Reset de todos os botões e artigos
    Object.values(tabs).forEach(({ btn, art }) => {
        const btnEl = document.getElementById(btn);
        const artEl = document.getElementById(art);
        if (btnEl) {
            btnEl.classList.remove('active');
            btnEl.style.background = 'transparent';
            btnEl.style.color      = 'var(--text-muted)';
        }
        if (artEl) artEl.style.display = 'none';
    });

    // Ativa a aba selecionada
    const selected = tabs[type];
    if (!selected) return;

    const selBtn = document.getElementById(selected.btn);
    const selArt = document.getElementById(selected.art);

    if (selBtn) {
        selBtn.classList.add('active');
        selBtn.style.background = 'var(--brand-blue)';
        selBtn.style.color      = 'white';
    }
    if (selArt) selArt.style.display = 'block';
};

// =============================================================================
// INICIALIZAÇÃO
// =============================================================================

document.addEventListener('DOMContentLoaded', () => {
    EditorialService.loadFeed();
});
