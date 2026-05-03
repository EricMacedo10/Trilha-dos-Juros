/**
 * Máquina de Gamificação - Jornada dos Depósitos
 * Gera engajamento e salva estado localmente.
 */

document.addEventListener('DOMContentLoaded', () => {

    // Referências do DOM - UI
    const gridContainer = document.getElementById('envelope-grid');
    const saldoTxt = document.getElementById('chal-saved');
    const jurosTxt = document.getElementById('chal-interest');
    const progressFill = document.getElementById('challenge-progress-fill');
    const progressStatus = document.getElementById('challenge-status-text');
    const btnReset = document.getElementById('btn-reset-challenge');
    const btnNewJourney = document.getElementById('btn-new-journey');
    const actionsPanel = document.getElementById('gamification-actions');

    // Referências do DOM - Setup
    const setupPanel = document.getElementById('journey-setup-panel');
    const progressBox = document.getElementById('journey-progress-box');
    const inputMeta = document.getElementById('chal-val-meta');
    const inputSteps = document.getElementById('chal-val-steps');
    const btnStart = document.getElementById('btn-start-journey');
    const displayMeta = document.getElementById('chal-display-meta');

    // Referências do Slider de Yield (CDI)
    const yieldSlider = document.getElementById('chal-yield-slider');
    const yieldSliderActive = document.getElementById('chal-yield-slider-active');
    const yieldDisplay = document.getElementById('chal-yield-display');
    const yieldCurrent = document.getElementById('chal-yield-current');
    const yieldLabelVal = document.getElementById('yield-label-val'); // Label KPI "Ganhos Passivos"

    const CHAVE_STORAGE = '@trilha_juros_jornada_v2';
    
    // Função auxiliar para sincronizar todos os displays de taxa
    function syncYieldUI(val) {
        if (yieldSlider) yieldSlider.value = val;
        if (yieldSliderActive) yieldSliderActive.value = val;
        if (yieldDisplay) yieldDisplay.textContent = `${val}%`;
        if (yieldCurrent) yieldCurrent.textContent = `${val}%`;
        if (yieldLabelVal) yieldLabelVal.textContent = val;
    }

    // Estado da Aplicação
    let state = carregarEstado();

    function carregarEstado() {
        const salvo = localStorage.getItem(CHAVE_STORAGE);
        if (salvo) {
            try {
                const parsed = JSON.parse(salvo);
                // Migração: se não tem yield definido (usuário antigo), define 100%
                if (!parsed.yieldCdi) parsed.yieldCdi = 100;
                return parsed;
            } catch (e) {
                return null;
            }
        }
        return null;
    }

    function salvarEstado() {
        localStorage.setItem(CHAVE_STORAGE, JSON.stringify(state));
        atualizarMetricas();
    }

    // Inicialização da Grid
    function renderGrid() {
        gridContainer.innerHTML = '';

        if (!state) {
            gridContainer.innerHTML = '<p style="color: var(--text-muted); text-align: center; grid-column: 1 / -1; padding: 2rem;">Configure sua jornada acima para gerar as etapas de depósito.</p>';
            return;
        }

        // Recuperar config
        const N = state.etapas;
        const M = state.metaFinal;

        /**
         * Calcula o valor unitário (U) ajustado por juros compostos
         * Para que Sum( (i*U) * (1+r)^(N-i) ) = Meta
         */
        const calculateBaseUnit = (M, N, yieldCdi) => {
            const rates = FinMath.getRates();
            const yieldFactor = (yieldCdi || 100) / 100;
            const cdiAnual = rates.cdi * yieldFactor;
            const r = FinMath.toMonthlyRate(cdiAnual); // Taxa periódica
            
            if (r <= 0) return M / ((N * (N + 1)) / 2);

            let sumFactor = 0;
            for (let i = 1; i <= N; i++) {
                sumFactor += i * Math.pow(1 + r, N - i);
            }
            return M / sumFactor;
        };

        // Base unitária U considerando o CDI escolhido
        const U = calculateBaseUnit(M, N, state.yieldCdi || 100);

        let somaReal = 0;
        let valorEnvelope = [];
        let novaCaixaCalculada = 0;

        for (let i = 1; i <= N; i++) {
            let val = i * U;
            if (i === N) {
                // Ajuste no último para garantir a soma exata (correção de centavos)
                val = M - somaReal;
            } else {
                val = Math.round(val * 100) / 100; // Arredondar para moedas (2 casas decimais)
            }
            somaReal += val;
            valorEnvelope.push(val);
            
            // Se este envelope estiver completo, somamos à nova caixa
            if (state.envelopesCompletos.includes(i - 1)) {
                novaCaixaCalculada += val;
            }
        }

        // Atualiza a caixa do estado para manter sincronia com a nova taxa
        if (state.caixa !== novaCaixaCalculada) {
            console.log(`[Gamificação] Sincronizando caixa: R$ ${state.caixa.toFixed(2)} -> R$ ${novaCaixaCalculada.toFixed(2)} (Motivo: Atualização de Taxas)`);
            state.caixa = novaCaixaCalculada;
            // Não salvamos aqui para evitar loops, o salvarEstado será chamado pelo toggle ou outras ações
        }

        for (let i = 0; i < N; i++) {
            const indexEnvelope = i;
            const val = valorEnvelope[i];

            const el = document.createElement('div');
            el.classList.add('envelope');

            // Formatando valor para o grid de forma amigável
            el.innerHTML = `<small>Depósito ${i + 1}</small><span>R$ ${val.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</span>`;
            el.style.display = 'flex';
            el.style.flexDirection = 'column';
            el.style.gap = '0.2rem';
            el.style.fontSize = '0.9rem';
            el.style.padding = '0.5rem';

            if (state.envelopesCompletos.includes(indexEnvelope)) {
                el.classList.add('completed');
            }

            el.addEventListener('click', () => {
                toggleEnvelope(indexEnvelope, el, val);
            });

            gridContainer.appendChild(el);
        }

        // Esconder setup, mostrar caixa de progresso e barra de botões
        setupPanel.style.display = 'none';
        progressBox.style.display = 'flex';
        if (actionsPanel) actionsPanel.style.display = 'flex';
        displayMeta.textContent = M.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
        
        // Atualiza UI de taxa
        syncYieldUI(state.yieldCdi || 100);
    }

    function toggleEnvelope(index, elemento, valorGanhado) {
        if (!state) return;
        const position = state.envelopesCompletos.indexOf(index);

        if (position > -1) {
            // Remover
            state.envelopesCompletos.splice(position, 1);
            state.caixa -= valorGanhado;
            elemento.classList.remove('completed');
        } else {
            // Adicionar
            state.envelopesCompletos.push(index);
            state.caixa += valorGanhado;
            elemento.classList.add('completed');
        }

        salvarEstado();
    }

    // Matemática de Atualização
    function calcularGanhosEstimados(valorCaixa) {
        // Busca o CDI real do motor matemático (FinMath)
        const rates = FinMath.getRates();
        const yieldFactor = (state.yieldCdi || 100) / 100;
        const cdiAnual = rates.cdi * yieldFactor;

        // Converte taxa anual para mensal de forma exata (Juros Compostos)
        const taxaMensal = FinMath.toMonthlyRate(cdiAnual);

        return valorCaixa * taxaMensal;
    }

    function atualizarMetricas() {
        if (!state) {
            saldoTxt.textContent = "R$ 0,00";
            jurosTxt.textContent = "+ R$ 0,00";
            progressFill.style.width = "0%";
            progressStatus.textContent = "0 / 0 depósitos completados";
            return;
        }

        const pctProgresso = (state.envelopesCompletos.length / state.etapas) * 100;

        // Atualizar Barra
        progressFill.style.width = `${pctProgresso}%`;
        progressStatus.textContent = `${state.envelopesCompletos.length} / ${state.etapas} depósitos completados`;

        // Textos Financeiros
        saldoTxt.textContent = `R$ ${state.caixa.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;

        const rendimentoMes = calcularGanhosEstimados(state.caixa);
        jurosTxt.textContent = `+ R$ ${rendimentoMes.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
    }

    // Listeners dos Sliders de Rendimento
    const handleYieldInput = (e) => {
        const val = e.target.value;
        syncYieldUI(val);
        if (state) {
            state.yieldCdi = parseInt(val);
            salvarEstado();
            renderGrid(); // Recalcula os envelopes em tempo real ao mexer no slider
        }
    };

    if (yieldSlider) yieldSlider.addEventListener('input', handleYieldInput);
    if (yieldSliderActive) yieldSliderActive.addEventListener('input', handleYieldInput);

    btnStart.addEventListener('click', () => {
        const meta = parseFloat(inputMeta.value);
        const etapas = parseInt(inputSteps.value);
        const yieldVal = yieldSlider ? parseInt(yieldSlider.value) : 100;

        if (isNaN(meta) || isNaN(etapas) || meta < 1 || etapas < 1) {
            alert("Por favor, preencha valores válidos para Meta e Etapas.");
            return;
        }

        state = {
            metaFinal: meta,
            etapas: etapas,
            yieldCdi: yieldVal,
            caixa: 0,
            envelopesCompletos: []
        };

        salvarEstado();
        renderGrid();
    });

    btnReset.addEventListener('click', () => {
        if (!state) return;
        const confirmado = confirm('Deseja zerar todos os depósitos marcados? O saldo voltará para R$ 0,00.');
        if (!confirmado) return;

        state.caixa = 0;
        state.envelopesCompletos = [];
        salvarEstado();
        renderGrid();
    });

    if (btnNewJourney) {
        btnNewJourney.addEventListener('click', () => {
            const confirmado = confirm(
                '⚠️ Atenção: Criar uma nova jornada irá apagar todo o seu progresso atual permanentemente.\n\nDeseja continuar?'
            );
            if (!confirmado) return;

            localStorage.removeItem(CHAVE_STORAGE);
            state = null;
            
            // Força a volta para o painel de setup
            renderGrid(); // Irá cair no bloco if(!state)
            
            setupPanel.style.display = 'flex';
            progressBox.style.display = 'none';
            if (actionsPanel) actionsPanel.style.display = 'none';
            
            atualizarMetricas();
        });
    }

    // Boot
    if (state) {
        syncYieldUI(state.yieldCdi || 100);
        renderGrid();
        atualizarMetricas();
    }

    // Escuta a API Real do BCB vinda do calculator.js para atualizar a Jornada
    document.addEventListener('ratesLoaded', () => {
        atualizarMetricas();
    });

});
