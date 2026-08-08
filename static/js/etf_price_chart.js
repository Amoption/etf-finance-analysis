// script.js
document.addEventListener('DOMContentLoaded', function () {
    const chartData = JSON.parse('{{ chart_data|safe }}');
    chartData.forEach(item => {
        const ctx = document.getElementById(`chart-${item.symbol}`).getContext('2d');
        const chart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: item.dates,
                datasets: [{
                    label: `${item.symbol} (${item.name}) - 收盘价`,
                    data: item.prices,
                    borderColor: 'rgba(75, 192, 192, 1)',
                    backgroundColor: 'rgba(75, 192, 192, 0.2)',
                    fill: true,
                    tension: 0.1
                }]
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
                            text: '收盘价'
                        }
                    }
                }
            }
        });
    });
});