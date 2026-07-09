/**
 * Monitor Interativo de Poder de Compra (IPCA Histórico)
 * Trilha dos Juros - Módulo de Impacto Visual
 */

const BuyingPowerMonitor = (function () {
    let chartInstance = null;

    async function init() {
        const ctx = document.getElementById('buyingPowerChart');
        if (!ctx) return;

        console.log('[Trilha] Iniciando Monitor de Poder de Compra...');

        try {
            // Busca dados históricos do BCB (Série 433 - IPCA Mensal)
            const res = await fetch('https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json&dataInicial=01/07/1994');
            if (!res.ok) throw new Error('Falha ao buscar dados do BCB');
            
            const data = await res.json();
            
            let accumulatedIndex = 1.0;
            const labels = [];
            const values = [];

            data.forEach((item, index) => {
                accumulatedIndex *= (1 + (parseFloat(item.valor) / 100));
                
                // Pegamos um ponto a cada 6 meses para não sobrecarregar o gráfico, mas mantemos o detalhe
                if (index % 6 === 0 || index === data.length - 1) {
                    const power = 100.0 / accumulatedIndex;
                    labels.push(item.data);
                    values.push(power.toFixed(2));
                }
            });

            renderChart(ctx, labels, values);
            updateSummary(values[values.length - 1]);

        } catch (error) {
            console.error('[Trilha] Erro no Monitor de Poder de Compra:', error);
            // Fallback se o BCB estiver offline ou CORS local
            const mockLabels = ['01/07/1994', '01/01/2000', '01/01/2010', '01/01/2020', '01/04/2026'];
            const mockValues = [100, 52.4, 27.8, 15.2, 11.36];
            renderChart(ctx, mockLabels, mockValues);
            updateSummary(11.36);
        }
    }

    function renderChart(ctx, labels, data) {
        if (chartInstance) chartInstance.destroy();

        const canvasCtx = ctx.getContext('2d');
        const isMobile = window.innerWidth < 768;
        
        // Gradiente para a área preenchida (Area Fill)

        const areaGradient = canvasCtx.createLinearGradient(0, 0, 0, 400);
        areaGradient.addColorStop(0, 'rgba(16, 185, 129, 0.45)');
        areaGradient.addColorStop(0.5, 'rgba(16, 185, 129, 0.1)');
        areaGradient.addColorStop(1, 'rgba(16, 185, 129, 0)');

        // Gradiente para a linha (Border Stroke Gradient)
        const lineGradient = canvasCtx.createLinearGradient(0, 0, 800, 0);
        lineGradient.addColorStop(0, '#34d399');   // Início (1994) mais brilhante
        lineGradient.addColorStop(0.5, '#10b981'); // Meio
        lineGradient.addColorStop(1, '#059669');   // Final (Hoje) mais profundo

        // Plugin Customizado para desenhar os rótulos de "R$ Valor" na linha
        const datalabelsPlugin = {
            id: 'lineLabels',
            afterDatasetsDraw(chart) {
                const { ctx, data, scales: { x, y } } = chart;
                ctx.save();
                
                // Configuração Estética Sênior
                ctx.font = 'bold 11px Inter, sans-serif';
                ctx.textBaseline = 'bottom';
                
                // Sombra para garantir leitura sobre o brilho da linha
                ctx.shadowBlur = 6;
                ctx.shadowColor = '#000';
                ctx.shadowOffsetY = 2;

                const dataset = data.datasets[0];
                const meta = chart.getDatasetMeta(0);

                // No mobile, ocultamos os labels de "R$ Valor" internos para não poluir
                if (isMobile) {
                    // Mostramos apenas o último valor de forma destacada no mobile
                    const lastIndex = data.datasets[0].data.length - 1;
                    const point = meta.data[lastIndex];
                    const value = `R$ ${parseFloat(dataset.data[lastIndex]).toLocaleString('pt-BR', {minimumFractionDigits: 2})}`;
                    
                    ctx.textAlign = 'right';
                    ctx.fillStyle = '#34d399';
                    ctx.fillText(value, point.x, point.y - 12);
                } else {
                    // Intervalo de exibição: Primeiro ponto, Último ponto, e a cada ~4 anos (8 pontos no array filtrado)
                    meta.data.forEach((point, index) => {
                        const isFirst = index === 0;
                        const isLast = index === data.length - 1;
                        const isInterval = index % 8 === 0;

                        if (isFirst || isLast || isInterval) {
                            const value = `R$ ${parseFloat(dataset.data[index]).toLocaleString('pt-BR', {minimumFractionDigits: 2})}`;
                            
                            // Alinhamento dinâmico para não cortar nas bordas
                            ctx.textAlign = isFirst ? 'left' : (isLast ? 'right' : 'center');
                            ctx.fillStyle = '#34d399';
                            
                            // Desenha o texto levemente acima do ponto
                            ctx.fillText(value, point.x, point.y - 12);
                        }
                    });
                }
                ctx.restore();

            }
        };

        chartInstance = new Chart(ctx, {
            type: 'line',
            plugins: [datalabelsPlugin],
            data: {
                labels: labels,
                datasets: [{
                    label: 'Poder de Compra (R$)',
                    data: data,
                    borderColor: lineGradient,
                    borderWidth: 4,
                    pointRadius: (ctx) => {
                        const index = ctx.dataIndex;
                        return (index === 0 || index === labels.length - 1 || index % 8 === 0) ? 5 : 0;
                    },
                    pointBackgroundColor: '#fff',
                    pointBorderColor: '#10b981',
                    pointBorderWidth: 2,
                    pointHoverRadius: 7,
                    pointHoverBackgroundColor: '#fff',
                    pointHoverBorderColor: '#10b981',
                    pointHoverBorderWidth: 4,
                    fill: true,
                    backgroundColor: areaGradient,
                    tension: 0.4,
                    segment: {
                        borderColor: (ctx) => lineGradient,
                    },
                    spanGaps: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                layout: {
                    padding: {
                        top: 40,
                        right: isMobile ? 20 : 45, // Margem de segurança
                        left: isMobile ? 5 : 10
                    }
                },

                animation: {
                    duration: 2000,
                    easing: 'easeOutQuart'
                },
                elements: {
                    line: {
                        borderCapStyle: 'round',
                        borderJoinStyle: 'round',
                        shadowBlur: 15,
                        shadowColor: 'rgba(16, 185, 129, 0.5)',
                        shadowOffsetY: 4
                    }
                },
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        mode: 'index',
                        intersect: false,
                        backgroundColor: 'rgba(9, 9, 11, 0.98)',
                        titleColor: '#a1a1aa',
                        titleFont: { family: 'Outfit', weight: '600' },
                        bodyColor: '#fff',
                        bodyFont: { family: 'Inter', size: 13 },
                        borderColor: 'rgba(16, 185, 129, 0.3)',
                        borderWidth: 1,
                        padding: 15,
                        cornerRadius: 12,
                        displayColors: false,
                        callbacks: {
                            label: function(context) {
                                return `R$ 100,00 valiam R$ ${parseFloat(context.raw).toLocaleString('pt-BR', {minimumFractionDigits: 2})}`;
                            }
                        }
                    }
                },
                scales: {
                    x: {
                        grid: { display: false },
                        ticks: {
                            color: '#94a3b8',
                            font: { size: isMobile ? 9 : 11, weight: '500' },
                            maxRotation: 0,
                            autoSkip: true,
                            maxTicksLimit: isMobile ? 5 : 8,
                            padding: isMobile ? 5 : 10,
                            callback: function(val, index) {

                                const label = this.getLabelForValue(val);
                                return label ? label.split('/')[2] : '';
                            }
                        }
                    },
                    y: {
                        min: 0,
                        max: 100,
                        grid: { 
                            color: 'rgba(255, 255, 255, 0.05)',
                            drawBorder: false
                        },
                        ticks: {
                            color: '#94a3b8',
                            font: { size: 11, weight: '500' },
                            padding: 10,
                            callback: function(value) { return 'R$ ' + value; }
                        }
                    }
                }
            }
        });
    }

    function updateSummary(currentValue) {
        const loss = ((100 - currentValue)).toFixed(2);
        const el = document.getElementById('buying-power-loss-pct');
        if (el) el.innerText = `-${loss}%`;
        
        const valEl = document.getElementById('buying-power-current-val');
        if (valEl) valEl.innerText = `R$ ${parseFloat(currentValue).toLocaleString('pt-BR', {minimumFractionDigits: 2})}`;
    }

    return { init };
})();

// Inicializa quando o DOM estiver pronto
document.addEventListener('DOMContentLoaded', () => {
    // Pequeno delay para priorizar o carregamento principal
    setTimeout(BuyingPowerMonitor.init, 1500);
});
