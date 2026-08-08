document.addEventListener('DOMContentLoaded', function () {
    const currencySelect = document.getElementById('currency-select');
    const startDateInput = document.getElementById('start-date');
    const endDateInput = document.getElementById('end-date');
    const daysInput = document.getElementById('days');
    const rateChartCanvas = document.getElementById('rate-chart');

    const rateChart = new Chart(rateChartCanvas, {
        type: 'line',
        data: {
            labels: [],
            datasets: [
                {
                    label: '预测汇率',
                    data: [],
                    borderColor: 'rgba(75, 192, 192, 1)',
                    borderWidth: 1,
                    fill: false
                },
                {
                    label: '实际汇率',
                    data: [],
                    borderColor: 'rgba(255, 99, 132, 1)',
                    borderWidth: 1,
                    fill: false
                }
            ]
        },
        options: {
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
                        text: '汇率'
                    }
                }
            }
        }
    });

    // 从后端获取货币信息
    async function fetchCurrencies() {
        const option = document.createElement('option');
        option.value = 'USD';
        option.textContent = `USD - 美元`;
        currencySelect.appendChild(option);
        const response = await fetch('/Exhkd/currencies/');
        const currencies = await response.json();
        currencies.forEach(currency => {
            const option = document.createElement('option');
            option.value = currency.code;
            option.textContent = `${currency.code} - ${currency.name}`;
            currencySelect.appendChild(option);
        });
    }

    // 更新图表
    async function updateChart(event) {
        event.preventDefault();
        const selectedCurrency = currencySelect.value;
        const startDate = startDateInput.value;
        const endDate = endDateInput.value;
        const days = daysInput.value;

        if (!startDate || !endDate) {
            alert("请选择起始日期和结束日期！");
            return;
        }

        const response = await fetch(`/Exhkd/predict_Ex_hkd_re/?code=${selectedCurrency}&start_time=${startDate}&end_time=${endDate}&days=${days}`);
        const data = await response.json();
        console.log("Data from API:", data);

        if (data.error) {
            alert(data.error);
            return;
        }

        const predictionDates = data.predictions.map(item => item.date);
        const predictionValues = data.predictions.map(item => item.value);

        const actualDates = data.actual_data.map(item => item.date);
        const actualValues = data.actual_data.map(item => item[selectedCurrency]);

        rateChart.data.labels = predictionDates;
        rateChart.data.datasets[0].data = predictionValues;
        rateChart.data.datasets[1].data = actualValues;
        rateChart.data.datasets[1].label = `实际汇率 (${selectedCurrency})`;
        rateChart.update();
    }

    document.getElementById('rate-form').addEventListener('submit', updateChart);

    fetchCurrencies();

    // 设置默认日期范围
    startDateInput.value = new Date(new Date().getFullYear() - 20, 0, 1).toISOString().split('T')[0]; // 20年前的1月1日
    endDateInput.value = new Date().toISOString().split('T')[0]; // 当前日期
    daysInput.value = 30;
});