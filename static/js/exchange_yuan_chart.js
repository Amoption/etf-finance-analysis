// 获取数据
const dates = JSON.parse('{{ dates | safe }}');
const groupData = JSON.parse('{{ group_data | safe }}');
const currencyGroups = JSON.parse('{{ currency_groups | safe }}');

// 创建图表
groupData.forEach((groupCurrencyData, index) => {
    const currencies = currencyGroups[index];
    const chartData = {
        labels: dates,
        datasets: currencies.map(currency => ({
            label: `${currency.name} (${currency.code.toUpperCase()})`,  // 显示中文名称和英文代码
            data: groupCurrencyData[currency.code],
            borderColor: `hsl(${Math.random() * 360}, 70%, 50%)`,  // 随机颜色
            borderWidth: 1,
            fill: false
        }))
    };

    const chartOptions = {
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
                    text: '汇率（100人民币兑换的货币数量）'
                },
                beginAtZero: true
            }
        },
        plugins: {
            legend: {
                display: true,
                position: 'top'
            }
        }
    };

    const ctx = document.getElementById(`exchangeChart${index}`).getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: chartData,
        options: chartOptions
    });
});