let chartInstance;

async function fetchETFList() {
    const response = await fetch('/fxfx/get_etf_list/');
    const etfList = await response.json();
    const select = document.getElementById('etf-select');
    select.innerHTML = '';
    etfList.forEach(etf => {
        const option = document.createElement('option');
        option.value = etf.symbol;
        option.textContent = `${etf.symbol} - ${etf.name}`;
        select.appendChild(option);
    });
}

async function fetchData(symbol, startDate, endDate, initialCapital, buyThreshold, sellThreshold, buyAmount) {
    const response = await fetch(`/fxfx/get_etf_data/?symbol=${symbol}&start_date=${startDate}&end_date=${endDate}&initial_capital=${initialCapital}&buy_threshold=${buyThreshold}&sell_threshold=${sellThreshold}&buy_amount=${buyAmount}`);
    return await response.json();
}

function initChart(data) {
    if (!data.dates || !data.total_values || data.dates.length === 0) {
        alert("No data available for the selected period.");
        return;
    }

    const ctx = document.getElementById('gridChart').getContext('2d');
    if (chartInstance) {
        chartInstance.destroy();
    }

    const chartData = {
        labels: data.dates,
        datasets: [
            {
                label: '原始投资组合价值',
                data: data.total_values,
                borderColor: 'rgba(75, 192, 192, 1)',
                borderWidth: 1,
                fill: false
            },
            {
                label: '标准风险排除投资组合价值',
                data: data.adjusted_total_values,
                borderColor: 'rgba(255, 99, 132, 1)',
                borderWidth: 1,
                fill: false
            },
            {
                label: '换手率',
                data: data.turnover_rates,
                borderColor: getRandomColor(),
                borderWidth: 1,
                fill: false
            }
        ]
    };

    if (data.exchange_rates && data.exchange_rates.length > 0) {
        const currencyCodes = Object.keys(data.exchange_rates[0]).filter(key => key !== 'date');
        currencyCodes.forEach(code => {
            const exchangeRateData = data.exchange_rates.map(item => item[code]);
            chartData.datasets.push({
                label: `汇率 (${code})`,
                data: exchangeRateData,
                borderColor: getRandomColor(),
                borderWidth: 1,
                fill: false
            });
        });
    }

    chartInstance = new Chart(ctx, {
        type: 'line',
        data: chartData,
        options: {
            scales: {
                x: {
                    type: 'category',
                    title: {
                        display: true,
                        text: '日期'
                    }
                },
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: '投资组合价值'
                    }
                }
            },
            plugins: {
                title: {
                    display: true,
                    text: 'ETF 网格交易策略效果'
                }
            }
        }
    });
}

function getRandomColor() {
    const letters = '0123456789ABCDEF';
    let color = '#';
    for (let i = 0; i < 6; i++) {
        color += letters[Math.floor(Math.random() * 16)];
    }
    return color;
}

function setMinMaxDate() {
    const today = new Date();
    const minDate = new Date(today.getFullYear() - 20, today.getMonth(), today.getDate());
    const maxDate = new Date(today.getFullYear() + 20, today.getMonth(), today.getDate());

    const startDateInput = document.getElementById('start-date');
    const endDateInput = document.getElementById('end-date');

    startDateInput.min = minDate.toISOString().split('T')[0];
    startDateInput.max = maxDate.toISOString().split('T')[0];

    endDateInput.min = minDate.toISOString().split('T')[0];
    endDateInput.max = maxDate.toISOString().split('T')[0];
}

document.addEventListener('DOMContentLoaded', () => {
    fetchETFList();
    setMinMaxDate();

    const submitBtn = document.getElementById('submit-btn');
    submitBtn.addEventListener('click', async () => {
        const symbol = document.getElementById('etf-select').value;
        const startDate = document.getElementById('start-date').value;
        const endDate = document.getElementById('end-date').value;
        const initialCapital = document.getElementById('initial-capital').value;
        const buyThreshold = document.getElementById('buy-threshold').value;
        const sellThreshold = document.getElementById('sell-threshold').value;
        const buyAmount = document.getElementById('buy-amount').value;

        const data = await fetchData(symbol, startDate, endDate, initialCapital, buyThreshold, sellThreshold, buyAmount);
        initChart(data);
    });
});