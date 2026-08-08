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

// 从后端获取数据并初始化图表和表格
async function fetchData(symbol, startDate, endDate, days) {
    const response = await fetch(`/fxfx/get_etf_data4/?symbol=${symbol}&start_time=${startDate}&end_time=${endDate}&days=${days}`);
    return await response.json();
}

// 初始化图表
function initChart(data) {
    if (!data.adjusted_data || data.adjusted_data.length === 0) {
        alert("No data available for the selected period.");
        return;
    }

    const ctx = document.getElementById('summaryChart').getContext('2d');
    if (chartInstance) {
        chartInstance.destroy(); // 销毁旧的图表实例
    }

    // 提取日期和各类数据
    const dates = data.adjusted_data.map(item => item.date);
    const actualChangePercentages = data.adjusted_data.map(item => item.actual_change_percentage);
    const predictedChangePercentages = data.adjusted_data.map(item => item.predicted_change_percentage);
    const adjustedChangePercentages = data.adjusted_data.map(item => item.adjusted_change_percentage);
    const standardChangePercentages = data.adjusted_data.map(item => item.standard_change_percentage); // 假设存在标准涨跌幅字段

    // 创建图表
    chartInstance = new Chart(ctx, {
        type: 'line', // 折线图
        data: {
            labels: dates, // X 轴标签
            datasets: [
                {
                    label: '实际涨跌幅 (%)',
                    data: actualChangePercentages,
                    borderColor: 'rgb(75,192,192)', // 线条颜色
                    backgroundColor: 'rgba(75, 192, 192, 0.2)', // 填充颜色
                    fill: true,
                    tension: 0.1 // 线条平滑度
                },
                {
                    label: '预测涨跌幅 (%)',
                    data: predictedChangePercentages,
                    borderColor: 'rgba(255, 99, 132, 1)', // 线条颜色
                    backgroundColor: 'rgba(255, 99, 132, 0.2)', // 填充颜色
                    fill: true,
                    tension: 0.1 // 线条平滑度
                },
                {
                    label: '调整后涨跌幅 (%)',
                    data: adjustedChangePercentages,
                    borderColor: 'rgba(54, 162, 235, 1)', // 线条颜色
                    backgroundColor: 'rgba(54, 162, 235, 0.2)', // 填充颜色
                    fill: true,
                    tension: 0.1 // 线条平滑度
                },
                {
                    label: '标准涨跌幅 (%)',
                    data: standardChangePercentages,
                    borderColor: 'rgb(255,131,64)', // 线条颜色
                    backgroundColor: 'rgb(246,214,184)', // 填充颜色
                    fill: true,
                    tension: 0.1 // 线条平滑度
                }
            ]
        },
        options: {
            responsive: true,
            scales: {
                x: {
                    title: {
                        display: true,
                        text: '日期'
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: '百分比'
                    }
                }
            },
            plugins: {
                legend: {
                    display: true
                }
            }
        }
    });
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
    const days = document.getElementById('days').value;

    if (!symbol || !startDate || !endDate || !days) {
        alert('请填写所有选项！');
        return;
    }

    const data = await fetchData(symbol, startDate, endDate, days);
    initChart(data);
});

// 页面加载时获取ETF列表并设置日期范围
document.addEventListener('DOMContentLoaded', () => {
    fetchETFList();
    setMinMaxDate();
});