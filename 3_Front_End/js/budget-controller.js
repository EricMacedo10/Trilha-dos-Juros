/**
 * Budget Controller - Gerencia o Dashboard de Orçamento Mensal
 * Salva os dados no localStorage para persistência local
 */

class BudgetController {
    constructor() {
        this.transactions = this.loadData();
        this.charts = {
            bar: null,
            donut: null
        };
        
        const today = new Date();
        this.currentMonth = today.getMonth();
        this.currentYear = today.getFullYear();
        this.isAnnualView = false;
        this.editingId = null; // Track if we are editing an existing transaction
        
        this.monthsNames = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro'];

        this.init();
    }

    loadData() {
        const data = localStorage.getItem('trilha_budget_data');
        if (data) {
            return JSON.parse(data);
        }
        
        // Mock data inicial ajustado para o mês atual
        const now = new Date();
        const y = now.getFullYear();
        const m = String(now.getMonth() + 1).padStart(2, '0');
        
        return [
            { id: 1, desc: 'Salário', amount: 8500.00, type: 'income', category: 'Salário', date: `${y}-${m}-05T12:00:00.000Z` },
            { id: 2, desc: 'Aluguel & Condomínio', amount: 2800.00, type: 'expense', category: 'Moradia', date: `${y}-${m}-10T12:00:00.000Z` },
            { id: 3, desc: 'Mercado Mensal', amount: 1200.00, type: 'expense', category: 'Alimentação', date: `${y}-${m}-15T12:00:00.000Z` },
            { id: 4, desc: 'Uber & Gasolina', amount: 450.00, type: 'expense', category: 'Transporte', date: `${y}-${m}-20T12:00:00.000Z` },
            { id: 5, desc: 'Restaurantes', amount: 300.00, type: 'expense', category: 'Lazer', date: `${y}-${m}-25T12:00:00.000Z` }
        ];
    }

    saveData() {
        localStorage.setItem('trilha_budget_data', JSON.stringify(this.transactions));
    }

    init() {
        this.bindEvents();
        this.setDefaultDate();
        this.updateUI();
    }
    
    setDefaultDate() {
        const dateInput = document.getElementById('trans-date');
        if(dateInput) {
            const today = new Date();
            const y = today.getFullYear();
            const m = String(today.getMonth() + 1).padStart(2, '0');
            const d = String(today.getDate()).padStart(2, '0');
            dateInput.value = `${y}-${m}-${d}`;
        }
    }

    bindEvents() {
        const btnAdd = document.getElementById('btn-add-transaction');
        const btnCancel = document.getElementById('btn-cancel-transaction');
        const btnSave = document.getElementById('btn-save-transaction');
        const formBox = document.getElementById('transaction-form');

        if(btnAdd) btnAdd.addEventListener('click', () => { formBox.style.display = 'block'; btnAdd.style.display = 'none'; });
        if(btnCancel) btnCancel.addEventListener('click', () => { formBox.style.display = 'none'; btnAdd.style.display = 'block'; this.clearForm(); });
        if(btnSave) btnSave.addEventListener('click', () => { this.addTransaction(); });

        // Time Navigation
        const btnPrev = document.getElementById('btn-prev-month');
        const btnNext = document.getElementById('btn-next-month');
        const btnToggleAnnual = document.getElementById('btn-toggle-annual');
        
        if(btnPrev) btnPrev.addEventListener('click', () => this.changeMonth(-1));
        if(btnNext) btnNext.addEventListener('click', () => this.changeMonth(1));
        if(btnToggleAnnual) btnToggleAnnual.addEventListener('click', () => this.toggleAnnualView());
        
        // Repeat UI toggle
        const checkRepeat = document.getElementById('trans-repeat');
        const repeatContainer = document.getElementById('repeat-months-container');
        if(checkRepeat) {
            checkRepeat.addEventListener('change', (e) => {
                repeatContainer.style.display = e.target.checked ? 'flex' : 'none';
            });
        }
    }
    
    changeMonth(offset) {
        if(this.isAnnualView) {
            this.currentYear += offset;
        } else {
            this.currentMonth += offset;
            if (this.currentMonth > 11) {
                this.currentMonth = 0;
                this.currentYear++;
            } else if (this.currentMonth < 0) {
                this.currentMonth = 11;
                this.currentYear--;
            }
        }
        this.updateUI();
    }
    
    toggleAnnualView() {
        this.isAnnualView = !this.isAnnualView;
        const btn = document.getElementById('btn-toggle-annual');
        const text = document.getElementById('annual-btn-text');
        
        if (this.isAnnualView) {
            btn.classList.add('active');
            text.textContent = 'Visão Mensal';
        } else {
            btn.classList.remove('active');
            text.textContent = 'Visão Anual';
        }
        this.updateUI();
    }

    clearForm() {
        document.getElementById('trans-desc').value = '';
        document.getElementById('trans-value').value = '';
        document.getElementById('trans-type').value = 'expense';
        document.getElementById('trans-category').value = 'Moradia';
        document.getElementById('trans-repeat').checked = false;
        document.getElementById('repeat-months-container').style.display = 'none';
        document.getElementById('trans-repeat-count').value = 1;
        
        // Show repeat checkbox container (hidden during edit)
        const repeatWrapper = document.getElementById('trans-repeat').parentElement;
        if(repeatWrapper) repeatWrapper.style.display = 'flex';
        
        this.editingId = null;
        this.setDefaultDate();
    }

    addTransaction() {
        const descInput = document.getElementById('trans-desc');
        const valueInput = document.getElementById('trans-value');
        const typeInput = document.getElementById('trans-type');
        const catInput = document.getElementById('trans-category');
        const dateInput = document.getElementById('trans-date');
        const repeatCheck = document.getElementById('trans-repeat');
        const repeatCountInput = document.getElementById('trans-repeat-count');

        const desc = descInput.value.trim();
        const amount = parseFloat(valueInput.value);
        const type = typeInput.value;
        const category = catInput.value;
        const baseDateStr = dateInput.value;

        if (!desc || isNaN(amount) || amount <= 0 || !baseDateStr) {
            alert('Por favor, preencha todos os campos corretamente.');
            return;
        }

        // Evitar timezone offset no date picker, fixando em T12:00:00
        const baseDate = new Date(`${baseDateStr}T12:00:00`);
        
        if (this.editingId) {
            // Update existing transaction
            const index = this.transactions.findIndex(t => t.id === this.editingId);
            if (index !== -1) {
                this.transactions[index].desc = desc;
                this.transactions[index].amount = amount;
                this.transactions[index].type = type;
                this.transactions[index].category = category;
                this.transactions[index].date = baseDate.toISOString();
            }
        } else {
            // Create new transaction(s)
            const isRepeat = repeatCheck.checked;
            const count = isRepeat ? parseInt(repeatCountInput.value) : 1;
            
            for (let i = 0; i < count; i++) {
                const txDate = new Date(baseDate);
                txDate.setMonth(txDate.getMonth() + i);
                
                const newTrans = {
                    id: Date.now() + i, // prevent identical IDs in fast loops
                    desc: count > 1 ? `${desc} (${i+1}/${count})` : desc,
                    amount,
                    type,
                    category,
                    date: txDate.toISOString()
                };
                this.transactions.push(newTrans);
            }
        }

        this.saveData();
        
        document.getElementById('transaction-form').style.display = 'none';
        document.getElementById('btn-add-transaction').style.display = 'block';
        this.clearForm();
        
        this.updateUI();
    }

    deleteTransaction(id) {
        this.transactions = this.transactions.filter(t => t.id !== id);
        this.saveData();
        this.updateUI();
    }
    
    editTransaction(id) {
        const trans = this.transactions.find(t => t.id === id);
        if (!trans) return;
        
        this.editingId = id;
        
        // Populate form
        document.getElementById('trans-desc').value = trans.desc;
        document.getElementById('trans-value').value = trans.amount;
        document.getElementById('trans-type').value = trans.type;
        document.getElementById('trans-category').value = trans.category;
        
        // Format date to YYYY-MM-DD
        const d = new Date(trans.date);
        const y = d.getFullYear();
        const m = String(d.getMonth() + 1).padStart(2, '0');
        const day = String(d.getDate()).padStart(2, '0');
        document.getElementById('trans-date').value = `${y}-${m}-${day}`;
        
        // Hide repeat options since we only edit single transactions
        const repeatWrapper = document.getElementById('trans-repeat').parentElement;
        if(repeatWrapper) repeatWrapper.style.display = 'none';
        
        // Show form
        document.getElementById('transaction-form').style.display = 'block';
        document.getElementById('btn-add-transaction').style.display = 'none';
        
        // Scroll to form (smoothly)
        document.getElementById('transaction-form').scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
    
    getFilteredTransactions() {
        return this.transactions.filter(t => {
            const d = new Date(t.date);
            if (this.isAnnualView) {
                return d.getFullYear() === this.currentYear;
            } else {
                return d.getMonth() === this.currentMonth && d.getFullYear() === this.currentYear;
            }
        });
    }

    updateUI() {
        // Atualizar display de Data
        const display = document.getElementById('budget-current-month-display');
        if (display) {
            if (this.isAnnualView) {
                display.textContent = `Ano de ${this.currentYear}`;
            } else {
                display.textContent = `${this.monthsNames[this.currentMonth]} ${this.currentYear}`;
            }
        }

        const filtered = this.getFilteredTransactions();
        
        this.calculateKPIs(filtered);
        this.renderList(filtered);
        this.renderCharts(filtered);
    }

    formatCurrency(value) {
        return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(value);
    }

    calculateKPIs(filtered) {
        let totalIncome = 0;
        let totalExpense = 0;

        filtered.forEach(t => {
            if (t.type === 'income') totalIncome += t.amount;
            else if (t.type === 'expense') totalExpense += t.amount;
        });

        const balance = totalIncome - totalExpense;

        document.getElementById('budget-total-income').textContent = this.formatCurrency(totalIncome);
        document.getElementById('budget-total-expense').textContent = this.formatCurrency(totalExpense);
        document.getElementById('budget-balance').textContent = this.formatCurrency(balance);

        const percentEl = document.getElementById('budget-percent-label');
        if (totalIncome > 0) {
            const percent = Math.round((totalExpense / totalIncome) * 100);
            percentEl.textContent = `${percent}%`;
            percentEl.style.color = percent > 90 ? '#ef4444' : (percent > 70 ? '#f59e0b' : '#10b981');
        } else {
            percentEl.textContent = '0%';
            percentEl.style.color = 'var(--text-main)';
        }
    }

    renderList(filtered) {
        const listEl = document.getElementById('transactions-list');
        listEl.innerHTML = '';

        if (filtered.length === 0) {
            listEl.innerHTML = '<div style="text-align: center; color: var(--text-muted); padding: 1rem;">Nenhum lançamento encontrado para este período.</div>';
            return;
        }

        // Ordenar por data decrescente
        const sorted = [...filtered].sort((a, b) => new Date(b.date) - new Date(a.date));

        sorted.forEach(t => {
            const isExpense = t.type === 'expense';
            const iconClass = isExpense ? 'ph-arrow-down-right' : 'ph-arrow-up-right';
            const typeClass = isExpense ? 'expense' : 'income';
            
            const txDate = new Date(t.date);
            const dateStr = `${String(txDate.getDate()).padStart(2, '0')}/${String(txDate.getMonth()+1).padStart(2, '0')}`;

            const item = document.createElement('div');
            item.className = 'transaction-item';
            item.innerHTML = `
                <div class="transaction-info">
                    <div class="transaction-icon ${typeClass}">
                        <i class="ph-bold ${iconClass}"></i>
                    </div>
                    <div class="transaction-details">
                        <span class="desc">${t.desc}</span>
                        <span class="cat">${t.category} &bull; ${dateStr}</span>
                    </div>
                </div>
                <div class="transaction-amount-actions">
                    <span class="transaction-amount ${typeClass}">
                        ${isExpense ? '-' : '+'}${this.formatCurrency(t.amount)}
                    </span>
                    <button class="btn-edit-trans" data-id="${t.id}" title="Editar">
                        <i class="ph-bold ph-pencil-simple"></i>
                    </button>
                    <button class="btn-delete-trans" data-id="${t.id}" title="Excluir">
                        <i class="ph-bold ph-trash"></i>
                    </button>
                </div>
            `;
            listEl.appendChild(item);
        });

        const deleteBtns = listEl.querySelectorAll('.btn-delete-trans');
        deleteBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const id = parseInt(e.currentTarget.getAttribute('data-id'));
                if(confirm('Tem certeza que deseja excluir este lançamento?')) {
                    this.deleteTransaction(id);
                }
            });
        });
        
        const editBtns = listEl.querySelectorAll('.btn-edit-trans');
        editBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const id = parseInt(e.currentTarget.getAttribute('data-id'));
                this.editTransaction(id);
            });
        });
    }

    renderCharts(filtered) {
        const ctxDonut = document.getElementById('budgetDonutChart');
        const ctxBar = document.getElementById('budgetBarChart');
        
        // Atualizar Título do Gráfico de Barras dependendo da View
        const barWrapper = ctxBar.closest('.chart-wrapper');
        const barTitle = barWrapper.querySelector('h4');

        if (!ctxDonut || !ctxBar) return;

        // Cálculos Globais do Período
        let totalIncome = 0;
        let totalExpense = 0;
        filtered.forEach(t => {
            if (t.type === 'income') totalIncome += t.amount;
            else if (t.type === 'expense') totalExpense += t.amount;
        });

        const available = totalIncome > totalExpense ? totalIncome - totalExpense : 0;
        const overBudget = totalExpense > totalIncome ? totalExpense - totalIncome : 0;
        
        // Cores Premium
        const brandBlue = '#3b82f6';
        const neonGreen = '#10b981';
        const dangerRed = '#ef4444';
        const warningYellow = '#f59e0b';
        const darkBg = 'rgba(255, 255, 255, 0.05)';

        // -------------------------
        // 1. Chart Donut (Sempre exibe Utilização do período atual)
        // -------------------------
        if(this.charts.donut) this.charts.donut.destroy();

        let donutLabels, donutData, donutColors;
        
        if (totalIncome === 0 && totalExpense === 0) {
            donutLabels = ['Sem dados'];
            donutData = [1];
            donutColors = [darkBg];
        } else if (totalExpense > totalIncome) {
            donutLabels = ['Despesas Cobertas', 'Estouro de Orçamento'];
            donutData = [totalIncome, overBudget];
            donutColors = [warningYellow, dangerRed];
        } else {
            donutLabels = ['Despesas', 'Disponível'];
            donutData = [totalExpense, available];
            donutColors = [brandBlue, neonGreen];
        }

        this.charts.donut = new Chart(ctxDonut, {
            type: 'doughnut',
            data: {
                labels: donutLabels,
                datasets: [{
                    data: donutData,
                    backgroundColor: donutColors,
                    borderWidth: 0,
                    hoverOffset: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: '75%',
                plugins: {
                    legend: { position: 'bottom', labels: { color: '#9ca3af', font: { family: 'Inter', size: 12 } } },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                let label = context.label || '';
                                if (label) label += ': ';
                                if (context.parsed !== null) {
                                    label += new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(context.parsed);
                                }
                                return label;
                            }
                        }
                    }
                }
            }
        });

        // -------------------------
        // 2. Chart Bar (Dinâmico: Mensal ou Anual)
        // -------------------------
        if(this.charts.bar) this.charts.bar.destroy();

        if (this.isAnnualView) {
            // Visão Anual: Gráfico de Barras Vertical (Meses vs Receitas/Despesas)
            barTitle.textContent = 'Histórico do Ano (Receitas x Despesas)';
            
            const monthlyData = Array.from({length: 12}, () => ({ income: 0, expense: 0 }));
            filtered.forEach(t => {
                const month = new Date(t.date).getMonth();
                if (t.type === 'income') monthlyData[month].income += t.amount;
                if (t.type === 'expense') monthlyData[month].expense += t.amount;
            });

            this.charts.bar = new Chart(ctxBar, {
                type: 'bar',
                data: {
                    labels: ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'],
                    datasets: [
                        {
                            label: 'Receitas',
                            data: monthlyData.map(d => d.income),
                            backgroundColor: neonGreen,
                            borderRadius: 4
                        },
                        {
                            label: 'Despesas',
                            data: monthlyData.map(d => d.expense),
                            backgroundColor: dangerRed,
                            borderRadius: 4
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { display: true, labels: { color: '#9ca3af' } },
                        tooltip: {
                            callbacks: {
                                label: function(context) {
                                    return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(context.parsed.y);
                                }
                            }
                        }
                    },
                    scales: {
                        x: { grid: { display: false }, ticks: { color: '#9ca3af' } },
                        y: { grid: { color: 'rgba(255, 255, 255, 0.05)' }, ticks: { color: '#9ca3af' } }
                    }
                }
            });
            
        } else {
            // Visão Mensal: Top Despesas por Categoria (Horizontal)
            barTitle.textContent = 'Top Despesas por Categoria';
            
            const expensesByCategory = {};
            filtered.forEach(t => {
                if(t.type === 'expense') {
                    expensesByCategory[t.category] = (expensesByCategory[t.category] || 0) + t.amount;
                }
            });

            const sortedCategories = Object.entries(expensesByCategory).sort((a, b) => b[1] - a[1]);
            const top5 = sortedCategories.slice(0, 5);
            const barLabels = top5.map(i => i[0]);
            const barData = top5.map(i => i[1]);

            this.charts.bar = new Chart(ctxBar, {
                type: 'bar',
                data: {
                    labels: barLabels,
                    datasets: [{
                        label: 'Despesas',
                        data: barData,
                        backgroundColor: 'rgba(59, 130, 246, 0.6)',
                        borderColor: brandBlue,
                        borderWidth: 1,
                        borderRadius: 4
                    }]
                },
                options: {
                    indexAxis: 'y',
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            callbacks: {
                                label: function(context) {
                                    return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(context.parsed.x);
                                }
                            }
                        }
                    },
                    scales: {
                        x: { grid: { color: 'rgba(255, 255, 255, 0.05)' }, ticks: { color: '#9ca3af' } },
                        y: { grid: { display: false }, ticks: { color: '#9ca3af' } }
                    }
                }
            });
        }
    }
}

// Inicializa o controller
document.addEventListener('DOMContentLoaded', () => {
    if (document.getElementById('budget-view')) {
        window.budgetController = new BudgetController();
    }
});
