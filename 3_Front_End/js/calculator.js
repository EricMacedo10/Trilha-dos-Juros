/**
 * Motor Matemático - Trilha dos Juros (Renda Fixa Premium)
 * Preciso, baseado no sistema financeiro brasileiro.
 */

const FinMath = (function () {

    // Taxas Base Iniciais (Sincronizadas pós-Copom: Selic Meta 13,75% a.a.)
    let SELIC_ANUAL_DEFAULT = 13.75; 
    let CDI_ANUAL_DEFAULT = 13.65; // CDI = Selic Meta - 0,10 (Convenção de mercado B3/Cetip)
    let IPCA_PROJETADO_DEFAULT = 4.10; 
    let TR_ANUAL_DEFAULT = 1.71; // TR acumulada oficial BCB (série 226) para o patamar atual de Selic

    /**
     * Calcula o rendimento anual da Poupança de acordo com a Lei nº 12.703/2012
     * - Selic > 8,5% a.a.: 0,5% ao mês + TR -> (1 + 0.005)^12 * (1 + TR/100) - 1
     * - Selic <= 8,5% a.a.: 70% da Selic anual + TR
     */
    function calcularPoupancaAnual(selic, tr) {
        if (selic > 8.5) {
            const fatorFixo = Math.pow(1 + 0.005, 12); // ~1.0616778 (6.1678% a.a.)
            const fatorTR = 1 + (tr / 100);
            return Math.round((fatorFixo * fatorTR - 1) * 10000) / 100;
        } else {
            return Math.round(((selic * 0.70) + tr) * 100) / 100;
        }
    }

    let POUPANCA_ANUAL = calcularPoupancaAnual(SELIC_ANUAL_DEFAULT, TR_ANUAL_DEFAULT);

    /**
     * Busca os indicadores reais (Selic, CDI, TR e IPCA) da API do Banco Central (BCB)
     */
    async function fetchRealRates() {
        console.log('[Trilha dos Juros] Sincronizando taxas oficiais com o Banco Central...');
        try {
            const endpoints = {
                selic: 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json',
                cdi: 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.4389/dados/ultimos/1?formato=json',
                ipcaMensal: 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados/ultimos/1?formato=json',
                ipca12m: 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.13522/dados/ultimos/1?formato=json',
                ipcaFocus: "https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/ExpectativasMercadoInflacao12Meses?$filter=Indicador%20eq%20'IPCA'%20and%20Suavizada%20eq%20'S'&$orderby=Data%20desc&$top=1&$format=json",
                trMensal: 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.226/dados/ultimos/12?formato=json'
            };

            // 1. Tenta carregar o hg.json (Padrão Nuclear Safety - Dados Sincronizados)
            const staticRes = await fetch('https://vn08xobog4.execute-api.us-east-1.amazonaws.com/v1/market').then(r => r.ok ? r.json() : null);
            if (staticRes && staticRes.results && staticRes.results.taxes) {
                const taxes = staticRes.results.taxes[0];
                if (taxes.selic && !isNaN(parseFloat(taxes.selic))) SELIC_ANUAL_DEFAULT = parseFloat(taxes.selic);
                if (taxes.cdi && !isNaN(parseFloat(taxes.cdi))) CDI_ANUAL_DEFAULT = parseFloat(taxes.cdi);
                console.log(`[Trilha] Verdade Monetária carregada via hg.json: Selic ${SELIC_ANUAL_DEFAULT}%`);
            }

            // 2. Busca indicadores complementares da API do Banco Central (BCB) - Máxima Autoridade Monetária
            const [selicRes, cdiRes, ipcaMensalRes, ipca12mRes, ipcaFocusRes, trRes] = await Promise.allSettled([
                fetch(endpoints.selic).then(r => r.ok ? r.json() : null),
                fetch(endpoints.cdi).then(r => r.ok ? r.json() : null),
                fetch(endpoints.ipcaMensal).then(r => r.ok ? r.json() : null),
                fetch(endpoints.ipca12m).then(r => r.ok ? r.json() : null),
                fetch(endpoints.ipcaFocus).then(r => r.ok ? r.json() : null),
                fetch(endpoints.trMensal).then(r => r.ok ? r.json() : null)
            ]);

            let realData = {
                selic: SELIC_ANUAL_DEFAULT,
                cdi: CDI_ANUAL_DEFAULT,
                ipcaMensal: 0.83, // Fallback (Fev/2026)
                ipca12m: 3.81, // IPCA Acumulado Real (Fev/2026 divulgado pelo IBGE)
                ipcaProjetado: 4.10 // Expectativa Focus 12m suavizada
            };

            if (selicRes.status === 'fulfilled' && selicRes.value && selicRes.value.length > 0) {
                const selicBCB = parseFloat(selicRes.value[0].valor);
                // Sanidade de dados: taxa numérica válida entre 0% e 50%
                if (!isNaN(selicBCB) && selicBCB > 0 && selicBCB < 50) {
                    realData.selic = selicBCB;
                    SELIC_ANUAL_DEFAULT = realData.selic;
                }
            }

            // O CDI oficial pelo BCB sofre atraso da série 4389. 
            // Seguindo a convenção de mercado e contornando o delay: CDI = Selic Meta - 0,10 a.a.
            realData.cdi = Math.round(Math.max(0, realData.selic - 0.10) * 100) / 100;
            CDI_ANUAL_DEFAULT = realData.cdi;

            if (ipcaMensalRes.status === 'fulfilled' && ipcaMonthlyVal(ipcaMensalRes.value)) {
                realData.ipcaMensal = parseFloat(ipcaMensalRes.value[0].valor);
            }

            if (ipca12mRes.status === 'fulfilled' && ipca12mRes.value && ipca12mRes.value.length > 0) {
                realData.ipca12m = parseFloat(ipca12mRes.value[0].valor);
            }

            if (ipcaFocusRes.status === 'fulfilled' && ipcaFocusRes.value && ipcaFocusRes.value.value && ipcaFocusRes.value.value.length > 0) {
                // Focus API retorna a mediana na chave "Mediana" dentro de "value"
                realData.ipcaProjetado = parseFloat(ipcaFocusRes.value.value[0].Mediana);
                IPCA_PROJETADO_DEFAULT = realData.ipcaProjetado;
            }

            // Função extra para garantir valor do IPCA mensal
            function ipcaMonthlyVal(val) { return val && val.length > 0; }

            // Processa a Taxa Referencial (TR) acumulada de 12 meses
            if (trRes.status === 'fulfilled' && Array.isArray(trRes.value) && trRes.value.length > 0) {
                let trAcumulada = 1.0;
                trRes.value.forEach(item => {
                    const v = parseFloat(item.valor) / 100;
                    if (!isNaN(v)) trAcumulada *= (1 + v);
                });
                const trCalculada = Math.round((trAcumulada - 1) * 10000) / 100;
                if (!isNaN(trCalculada) && trCalculada >= 0 && trCalculada < 15) {
                    realData.tr = trCalculada;
                    TR_ANUAL_DEFAULT = realData.tr;
                }
            } else {
                realData.tr = TR_ANUAL_DEFAULT;
            }

            // Atualiza poupança baseada na nova Selic e TR oficial (Lei 12.703/2012)
            POUPANCA_ANUAL = calcularPoupancaAnual(SELIC_ANUAL_DEFAULT, TR_ANUAL_DEFAULT);

            console.log(`[Trilha dos Juros] Indicadores BCB sintonizados: Selic ${realData.selic}% | CDI ${realData.cdi}% | TR 12m ${TR_ANUAL_DEFAULT}% | Poupança ${POUPANCA_ANUAL}% | IPCA 12m ${realData.ipca12m}% | IPCA Focus ${realData.ipcaProjetado}%`);

            // Dispara evento global para o Ticker e UI
            document.dispatchEvent(new CustomEvent('ratesLoaded', {
                detail: {
                    selic: realData.selic,
                    cdi: realData.cdi,
                    tr: TR_ANUAL_DEFAULT,
                    poupanca: POUPANCA_ANUAL,
                    ipca: realData.ipca12m, // Realizado 12m
                    ipcaMensal: realData.ipcaMensal, // Realizado 1 mês
                    ipcaProjetado: realData.ipcaProjetado // Projeção Focus 12m (Suavizada)
                }
            }));

        } catch (error) {
            console.warn('[Trilha dos Juros] Fallback: Usando taxas offline por erro de rede inesperado.', error);
        }
    }

    // Inicia a busca asíncrona log ao carregar
    fetchRealRates();

    /**
     * Tabela Regressiva Tradicional de IR
     * @param {number} dias Corridos no investimento
     * @returns {number} Alíquota a descontar sobre o lucro (ex: 0.225 para 22,5%)
     */
    function getTaxRate(dias) {
        if (dias <= 180) return 0.225;
        if (dias <= 360) return 0.200;
        if (dias <= 720) return 0.175;
        return 0.150;
    }

    /**
     * Converte Taxa Anual para Mensal de forma Exata (Juros Compostos)
     * @param {number} rateAnual Taxa em porcentagem (ex: 10.65)
     * @returns {number} Fator Mensal (ex: 0.0084 para 0.84% a.m.)
     */
    function toMonthlyRate(rateAnual) {
        return Math.pow(1 + (rateAnual / 100), 1 / 12) - 1;
    }

    /**
     * Simula a evolução do capital no tempo
     * @param {string} tipo (cdb, lci, poupanca)
     * @param {number} valorInicial 
     * @param {number} aporteMensal 
     * @param {number} meses 
     * @param {number} rentabilidadeValor (Ex: 110 para 110% do CDI, ou 12.0 para % a.a.)
     * @param {string} tipoRentabilidade ('pos' ou 'pre')
     * @returns {Object} Dados completos da simulação incluindo histórico
     */
    function simulate(tipo, valorInicial, aporteMensal, meses, rentabilidadeValor = 100, tipoRentabilidade = 'pos') {

        let taxaAnual = 0;
        let isentoIR = false;

        if (tipo === 'poupanca') {
            taxaAnual = POUPANCA_ANUAL;
            isentoIR = true;
        } else if (tipo === 'lci') {
            taxaAnual = tipoRentabilidade === 'pos' ? CDI_ANUAL_DEFAULT * (rentabilidadeValor / 100) : rentabilidadeValor;
            isentoIR = true;
        } else {
            // CDB ou Padrão Tributado
            taxaAnual = tipoRentabilidade === 'pos' ? CDI_ANUAL_DEFAULT * (rentabilidadeValor / 100) : rentabilidadeValor;
        }

        const taxaMensal = toMonthlyRate(taxaAnual);
        
        // Ponto de partida inicial (Início / Mês 0) para permitir gráfico contínuo desde o 1º mês
        const historico = [{
            mes: 0,
            rendimentoMes: 0,
            saldo: valorInicial,
            investido: valorInicial
        }];

        // Simulação Mês a Mês
        let saldoAcumulado = valorInicial;
        let totalInvestido = valorInicial;

        for (let i = 1; i <= meses; i++) {
            let rendimentoMes = saldoAcumulado * taxaMensal;
            saldoAcumulado += rendimentoMes;

            saldoAcumulado += aporteMensal;
            totalInvestido += aporteMensal;

            historico.push({
                mes: i,
                rendimentoMes: rendimentoMes,
                saldo: saldoAcumulado,
                investido: totalInvestido
            });
        }

        const lucroBrutoTotal = saldoAcumulado - totalInvestido;
        const diasTotais = meses * 30; // Aproximação comercial

        let descontoIR = 0;
        if (!isentoIR && lucroBrutoTotal > 0) {
            // Em uma calculadora exata de banco, o IR é calculado por aporte. 
            // Para simplificação visual, aplicamos o peso médio baseando na tabela.
            const aliquota = getTaxRate(diasTotais);
            descontoIR = lucroBrutoTotal * aliquota;
        }

        const valorLiquido = saldoAcumulado - descontoIR;
        // Alíquota de IR aplicada (para dicas de otimização fiscal no Parecer Inteligente)
        const aliquotaIR = isentoIR ? 0 : getTaxRate(diasTotais);

        return {
            dadosGerais: {
                // Parâmetros de Entrada (expostos para o Parecer Inteligente)
                valorInicial: valorInicial,
                duracaoMeses: meses,
                taxaAnualUsada: taxaAnual,
                aliquotaIR: aliquotaIR,
                isentoIR: isentoIR,
                // Resultados Calculados
                totalInvestido: totalInvestido,
                lucroBruto: lucroBrutoTotal,
                impostoRetido: descontoIR,
                valorLiquido: valorLiquido
            },
            historicoMensal: historico
        };
    }


    return {
        simulate,
        toMonthlyRate,
        getRates: () => ({ 
            selic: SELIC_ANUAL_DEFAULT, 
            cdi: CDI_ANUAL_DEFAULT, 
            tr: TR_ANUAL_DEFAULT,
            poupanca: POUPANCA_ANUAL,
            ipca: IPCA_PROJETADO_DEFAULT 
        })
    };

})();
