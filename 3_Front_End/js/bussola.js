document.addEventListener('DOMContentLoaded', () => {
    const btnAnalyze = document.getElementById('btn-analyze');
    
    // Função para formatar moeda BR
    const formatBRL = (value) => {
        return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(value);
    };

    // Motor de Análise
    btnAnalyze.addEventListener('click', () => {
        // Coleta de dados
        const renda = parseFloat(document.getElementById('inp-renda').value) || 0;
        const divida = parseFloat(document.getElementById('inp-divida').value) || 0;
        const bens = parseFloat(document.getElementById('inp-bens').value) || 0;
        
        const fluxo = document.getElementById('sel-fluxo').value; // 'sobra', 'empata', 'falta'
        const tipoDivida = document.getElementById('sel-tipo-divida').value; // 'cartao', 'pessoal', 'financiamento', 'consumo', 'nenhuma'
        const idadeDivida = document.getElementById('chk-idade-divida').checked; // boolean

        // Cálculos Financeiros Macros
        const patrimonioLiquido = bens - divida;
        const mesesParaPagar = renda > 0 ? (divida / renda) : (divida > 0 ? 999 : 0);
        
        // Exibir painel
        document.getElementById('results-placeholder').style.display = 'none';
        document.getElementById('results-content').style.display = 'flex';

        // Destacar a logo da parceira (IBA Advogados) na sidebar
        const ibaLogo = document.getElementById('iba-logo-sidebar');
        const ibaText = document.getElementById('iba-text-sidebar');
        if (ibaLogo) {
            ibaLogo.style.height = '75px';
            ibaLogo.style.filter = 'grayscale(0%)';
            ibaLogo.style.opacity = '1';
            ibaLogo.style.borderColor = 'rgba(139, 92, 246, 0.4)';
            ibaLogo.style.boxShadow = '0 0 20px rgba(139, 92, 246, 0.2)';
            if (ibaText) ibaText.style.opacity = '1';
        }

        // -------------------------------------------------------------
        // REGRA 01: O Balde Furado
        // -------------------------------------------------------------
        const alertBalde = document.getElementById('alert-balde-furado');
        if (fluxo === 'falta') {
            alertBalde.style.display = 'block';
        } else {
            alertBalde.style.display = 'none';
        }

        // -------------------------------------------------------------
        // REGRA 03: Prescrição STJ
        // -------------------------------------------------------------
        const alertPrescricao = document.getElementById('alert-prescricao');
        if (idadeDivida) {
            alertPrescricao.style.display = 'block';
        } else {
            alertPrescricao.style.display = 'none';
        }

        // -------------------------------------------------------------
        // SCORE DE SAÚDE
        // -------------------------------------------------------------
        const scoreEl = document.getElementById('health-score');
        const scoreDesc = document.getElementById('health-desc');
        
        let score = 100;
        
        // Penalidades de Score
        if (fluxo === 'falta') score -= 30;
        else if (fluxo === 'empata') score -= 15;
        
        if (patrimonioLiquido < 0) score -= 20;
        
        if (tipoDivida === 'cartao' || tipoDivida === 'consumo') score -= 25;
        
        if (mesesParaPagar > 60) score -= 25; // Mais de 5 anos de renda comprometida total
        else if (mesesParaPagar > 24) score -= 15;
        
        score = Math.max(0, Math.min(100, score));
        
        scoreEl.innerText = `${score}/100`;
        scoreEl.className = 'score-display'; // reset
        
        if (score >= 80) {
            scoreEl.classList.add('score-good');
            scoreDesc.innerText = "Sua estrutura está excelente. Continue focando na sua liberdade financeira e tranquilidade.";
        } else if (score >= 40) {
            scoreEl.classList.add('score-warning');
            scoreDesc.innerText = "Sinal Amarelo. Há um descompasso nos números, mas com pequenos ajustes de rota você retoma o controle.";
        } else {
            scoreEl.classList.add('score-danger');
            scoreDesc.innerText = "Atenção Total, mas sem pânico. Os números indicam sobrecarga, mas a lei oferece ferramentas de blindagem e pausa para você se reerguer.";
        }

        const resPat = document.getElementById('res-patrimonio');
        resPat.innerText = formatBRL(patrimonioLiquido);
        if (patrimonioLiquido < 0) {
            resPat.style.color = 'var(--hazard-red)';
        } else {
            resPat.style.color = 'var(--neon-green)';
        }

        document.getElementById('res-meses').innerText = divida === 0 ? "0 meses" : (mesesParaPagar > 120 ? "+ de 10 anos" : `${Math.round(mesesParaPagar)} meses`);

        // -------------------------------------------------------------
        // INSIGHT SÊNIOR (Plano de Ação Estratégico)
        // -------------------------------------------------------------
        const insightText = document.getElementById('insight-text');
        
        if (divida === 0 || tipoDivida === 'nenhuma') {
            const cdiRef = (window.FinMath && typeof window.FinMath.getRates === 'function') 
                ? `${window.FinMath.getRates().cdi.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}%`
                : "13,65%";
            insightText.innerHTML = `O dinheiro é um excelente escravo, mas um péssimo mestre. Sem dívidas, sua meta matemática deve ser acelerar os aportes. <br><br><strong>Próximo passo:</strong> Use o 'Simulador' para projetar seu caminho para a liberdade financeira usando o CDI atual de ${cdiRef}.`;
        } else {
            let conselho = "";
            
            // Prioridade 1: Estancar juros altos
            if (tipoDivida === 'cartao') {
                conselho += "<strong>Matematicamente absoluto:</strong> Dívidas de cartão ou cheque especial (juros de ~450% a.a.) não podem ser pagas gradativamente com sobras pequenas. Se possível, faça uma <strong>Substituição de Dívida</strong> (pegue um crédito mais barato, como consignado ou garantia, a ~20% a.a.) para quitar os cartões à vista. ";
            } else if (tipoDivida === 'consumo') {
                conselho += "<strong>Emergência Básica:</strong> Dívidas de consumo (luz, água, condomínio) têm risco de corte de serviço essencial e perda do lar. Essa é sua prioridade zero de caixa. Negocie com as concessionárias parcelamentos longos imediatos. ";
            } else if (tipoDivida === 'financiamento') {
                conselho += "Financiamentos (veículos/imóveis) costumam ter taxas civilizadas. Se não há atrasos, mantenha os pagamentos. Se houver sobras no mês, <strong>amortize de trás pra frente</strong> (reduzindo o prazo) para extinguir os juros embutidos e acelerar a quitação. ";
            } else {
                conselho += "Para empréstimos comuns, a recomendação é focar em quitar aceleradamente os de maior taxa de juros (Avalanche) ou de menor saldo (Bola de Neve). ";
            }

            // Prioridade 2: Liquidez e Patrimônio (Tonalidade Acolhedora)
            if (patrimonioLiquido > 0 && tipoDivida === 'cartao') {
                conselho += "<br><br><strong>Visão de Esperança:</strong> A excelente notícia é que você possui Patrimônio Positivo. Seus bens são maiores que suas dívidas! Você não está no fundo do poço, pelo contrário, tem uma base sólida. O próximo passo é reorganizar essa estrutura sem pressa e sem pressão. Existem excelentes soluções jurídicas para proteger seu patrimônio dos juros abusivos. Recomendamos fortemente o apoio do nosso parceiro <strong>IBA Advogados</strong> (especialistas em defesa dos seus direitos) para blindar o que é seu e negociar de igual para igual com os bancos.";
            } else if (fluxo === 'falta' && bens > 0) {
                conselho += "<br><br><strong>Proteção do seu Esforço:</strong> Entendemos que o orçamento está apertado, mas você construiu um patrimônio e ele precisa ser preservado. Não tome nenhuma decisão precipitada. A lei está do seu lado. Um bom planejamento jurídico pode suspender cobranças abusivas e te dar fôlego para reestruturar as contas mensais com calma e dignidade.";
            } else if (fluxo === 'sobra') {
                conselho += "<br><br><strong>Caminho Aberto:</strong> Você já venceu a parte mais difícil: tem sobras mensais. Isso te dá um poder de negociação gigantesco. Use esse fôlego não para aceitar a primeira oferta do banco, mas para poupar e fazer propostas de quitação à vista com enormes descontos no futuro.";
            }

            // Lei do Superendividamento
            if (mesesParaPagar > 60 && tipoDivida !== 'financiamento' && fluxo !== 'sobra') {
                conselho += "<br><br><strong>Lei do Superendividamento (Sua Proteção de Estado):</strong> O peso da dívida está alto, mas você está completamente amparado pela Lei 14.181/2021. Você tem o direito inegociável ao 'Mínimo Existencial' (comida, moradia e saúde em primeiro lugar). Um advogado especialista pode exigir na justiça uma repactuação em bloco das suas dívidas, que pode te dar até 180 dias de suspensão de pagamentos para você respirar e colocar a vida em ordem. Você não está sozinho nessa luta.";
            }

            insightText.innerHTML = conselho;
        }


        // -------------------------------------------------------------
        // WIDGET ESQUERDO: Termômetro + Trust Badge
        // -------------------------------------------------------------
        const leftWidget = document.getElementById('left-column-widget');
        const barraCrit = document.getElementById('criticidade-barra');
        const txtCrit = document.getElementById('criticidade-texto');
        const subCrit = document.getElementById('criticidade-subtexto');

        if (leftWidget) {
            leftWidget.style.display = 'block';
            const criticidade = Math.max(5, 100 - score);

            if (barraCrit) {
                barraCrit.style.width = '0%';
                setTimeout(() => { barraCrit.style.width = criticidade + '%'; }, 150);
            }

            if (score >= 70) {
                if (barraCrit) { barraCrit.style.background = 'var(--neon-green)'; barraCrit.style.boxShadow = '0 0 10px rgba(16,185,129,0.5)'; }
                if (txtCrit)  { txtCrit.innerText = 'Risco Baixo (Controlado)'; txtCrit.style.color = 'var(--neon-green)'; }
                if (subCrit)    subCrit.innerText = 'Sua estrutura está segura. Foco total em construção de patrimônio.';
            } else if (score >= 40) {
                if (barraCrit) { barraCrit.style.background = '#f59e0b'; barraCrit.style.boxShadow = '0 0 10px rgba(245,158,11,0.5)'; }
                if (txtCrit)  { txtCrit.innerText = 'Risco Moderado (Atenção)'; txtCrit.style.color = '#f59e0b'; }
                if (subCrit)    subCrit.innerText = 'A luz amarela acendeu. O vazamento precisa ser estancado antes que piore.';
            } else {
                if (barraCrit) { barraCrit.style.background = 'var(--hazard-red)'; barraCrit.style.boxShadow = '0 0 10px rgba(239,68,68,0.5)'; }
                if (txtCrit)  { txtCrit.innerText = 'Risco Máximo (Alerta Vermelho)'; txtCrit.style.color = 'var(--hazard-red)'; }
                if (subCrit)    subCrit.innerText = 'Possibilidade de superendividamento. Ação jurídica fortemente recomendada.';
            }
        }

    }); // Fim do click listener
}); // Fim do DOMContentLoaded
