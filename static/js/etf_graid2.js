// script.js
let chartInstance; // 用于存储当前的图表实例

// 获取ETF列表
async function fetchETFList() {
    const response = await fetch('/fxfx/get_etf_list/');
    const etfList = await response.json();
    const select = document.getElementById('etf-select');
    select.innerHTML = ''; // 清空之前的选项
    etfList.forEach(etf => {
        const option = document.createElement('option');
        option.value = etf.symbol;
        option.textContent = `${etf.symbol} - ${etf.name}`;
        select.appendChild(option);
    });
}

// 从后端获取数据并初始化图表
async function fetchData(symbol, startDate, endDate, initialCapital, buyThreshold, sellThreshold, buyAmount) {
    const response = await fetch(`/fxfx/get_etf_data2/?symbol=${symbol}&start_date=${startDate}&end_date=${endDate}&initial_capital=${initialCapital}&buy_threshold=${buyThreshold}&sell_threshold=${sellThreshold}&buy_amount=${buyAmount}`);
    return await response.json();
}

// 初始化图表
function initChart(data) {
    if (!data.dates || !data.total_values || data.dates.length === 0) {
        alert("No data available for the selected period.");
        return;
    }

    const ctx = document.getElementById('gridChart').getContext('2d');
    if (chartInstance) {
        chartInstance.destroy(); // 销毁旧的图表实例
    }

    // 创建图表数据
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
                label: '调整后的投资组合价值',
                data: data.adjusted_total_values,
                borderColor: 'rgba(255, 99, 132, 1)', // 红色
                borderWidth: 1,
                fill: false
            },
            {
                label: 'ETF对冲投资组合价值', // 新增etf_attack数据集
                data: data.etf_attack_total_values,
                borderColor: 'rgba(255, 206, 86, 1)', // 黄色
                borderWidth: 1,
                fill: false
            },
            {
                label: '换手率',
                data: data.turnover_rates,  // 添加换手率数据
                borderColor: getRandomColor(),
                borderWidth: 1,
                fill: false
            }
        ]
    };

    // 添加汇率数据到图表中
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

// 生成随机颜色
function getRandomColor() {
    const letters = '0123456789ABCDEF';
    let color = '#';
    for (let i = 0; i < 6; i++) {
        color += letters[Math.floor(Math.random() * 16)];
    }
    return color;
}

// 设置日期输入框的范围为当前时间前后20年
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

// 绑定按钮点击事件
document.getElementById('submit-btn').addEventListener('click', async () => {
    const symbol = document.getElementById('etf-select').value;
    const startDate = document.getElementById('start-date').value;
    const endDate = document.getElementById('end-date').value;
    const initialCapital = parseFloat(document.getElementById('initial-capital').value);
    const buyThreshold = parseFloat(document.getElementById('buy-threshold').value);
    const sellThreshold = parseFloat(document.getElementById('sell-threshold').value);
    const buyAmount = parseFloat(document.getElementById('buy-amount').value);

    if (!symbol || !startDate || !endDate) {
        alert('请填写所有选项！');
        return;
    }

    const data = await fetchData(symbol, startDate, endDate, initialCapital, buyThreshold, sellThreshold, buyAmount);
    initChart(data);
});

// 页面加载时获取ETF列表并设置日期范围
document.addEventListener('DOMContentLoaded', () => {
    fetchETFList();
    setMinMaxDate();
});