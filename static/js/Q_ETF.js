// 获取所有 ETF 名称并填充到下拉菜单
async function loadETFNames() {
    const response = await fetch('/api/etf-names/');
    const data = await response.json();
    const selectElement = document.getElementById('symbol-select');
    selectElement.innerHTML = ''; // 清空下拉菜单

    data.forEach(etf => {
        const option = document.createElement('option');
        option.value = etf.symbol;
        option.textContent = `${etf.symbol} - ${etf.name}`;
        selectElement.appendChild(option);
    });
}

// 查询 ETF 信息
document.getElementById('query-button').addEventListener('click', async () => {
    const symbol = document.getElementById('symbol-select').value;
    const yearRange = document.getElementById('year-select').value;
    const response = await fetch(`/api/etf/${symbol}/`);
    const data = await response.json();

    if (response.ok) {
        const resultDiv = document.getElementById('result');
        resultDiv.innerHTML = `
            <h2>ETF 信息</h2>
            <p>Symbol: ${data.info.symbol}</p>
            <p>Name: ${data.info.name}</p>
        `;

        // 根据选择的年份范围筛选数据
        let selectedData;
        if (yearRange === "2012_2016") {
            selectedData = data.data_2012_2016;
        } else if (yearRange === "2017_2021") {
            selectedData = data.data_2017_2021;
        } else if (yearRange === "2022_2026") {
            selectedData = data.data_2022_2026;
        }

        // 创建表格
        const table = document.createElement('table');
        table.classList.add('table', 'table-striped');

        // 添加表头
        const headerRow = document.createElement('tr');
        const headers = ["日期", "开盘价", "收盘价", "最高价", "最低价", "成交量", "成交额", "振幅", "涨跌幅", "涨跌额", "换手率"];
        headers.forEach(headerText => {
            const th = document.createElement('th');
            th.textContent = headerText;
            headerRow.appendChild(th);
        });
        table.appendChild(headerRow);

        // 添加数据行
        selectedData.forEach(item => {
            const row = document.createElement('tr');
            const cells = [
                item.date,
                item.open_price,
                item.close_price,
                item.high_price,
                item.low_price,
                item.volume,
                item.turnover,
                item.amplitude,
                item.change_percentage,
                item.change_amount,
                item.turnover_rate
            ];

            cells.forEach(cellText => {
                const td = document.createElement('td');
                td.textContent = cellText;
                row.appendChild(td);
            });
            table.appendChild(row);
        });

        // 将表格添加到结果区域
        resultDiv.appendChild(table);

        // 获取图表数据
        const chartResponse = await fetch(`/api/get_etf_chart/?symbol=${symbol}`);
        const chartData = await chartResponse.json();

        // 清空之前的图表
        const ctx = document.getElementById('chart-container').getContext('2d');
        if (window.myChart) {
            window.myChart.destroy(); // 销毁之前的图表实例
        }

        // 创建新的图表
        window.myChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: chartData.dates,
                datasets: [{
                    label: `${chartData.name} (${chartData.symbol})`,
                    data: chartData.prices,
                    borderColor: 'rgba(75, 192, 192, 1)',
                    borderWidth: 1,
                    fill: false
                }]
            },
            options: {
                responsive: true,
                scales: {
                    x: {
                        type: 'time',
                        time: {
                            unit: 'month',
                            tooltipFormat: 'll' // 显示更友好的日期格式
                        }
                    },
                    y: {
                        beginAtZero: false
                    }
                }
            }
        });
    } else {
        alert(data.error);
    }
});

// 页面加载时加载 ETF 名称列表
document.addEventListener('DOMContentLoaded', loadETFNames);