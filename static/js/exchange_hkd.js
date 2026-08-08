const currencySelect = document.getElementById('currency-select');
const startYearSelect = document.getElementById('start-year');
const endYearSelect = document.getElementById('end-year');
const updateChartButton = document.getElementById('update-chart');
const rateChartCanvas = document.getElementById('rate-chart');

const rateChart = new Chart(rateChartCanvas, {
    type: 'line',
    data: {
        labels: [],
        datasets: [{
            label: '港币汇率',
            data: [],
            borderColor: 'rgba(75, 192, 192, 1)',
            borderWidth: 1,
            fill: false
        }]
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

// 动态填充年份选项
function populateYearOptions() {
    const currentYear = new Date().getFullYear();
    const startYear = currentYear - 20; // 从当前年份往前推20年
    for (let year = startYear; year <= currentYear; year++) {
        const option = document.createElement('option');
        option.value = year;
        option.textContent = year;
        startYearSelect.appendChild(option);
        endYearSelect.appendChild(option.cloneNode(true));
    }
    startYearSelect.value = startYear;
    endYearSelect.value = currentYear;
}

// 更新图表
async function updateChart() {
    const selectedCurrency = currencySelect.value;
    const startYear = startYearSelect.value;
    const endYear = endYearSelect.value;

    const response = await fetch(`/Exhkd/rates/${selectedCurrency}/?start_year=${startYear}&end_year=${endYear}`);
    const data = await response.json();
    console.log("Data from API:", data);

    const validData = data.dates.map((date, index) => {
        if (data.rates[index] !== null) {
            return { date, rate: data.rates[index] };
        }
    }).filter(Boolean);

    rateChart.data.labels = validData.map(item => item.date);
    rateChart.data.datasets[0].data = validData.map(item => item.rate);
    rateChart.data.datasets[0].label = `HKD（港币）对 ${selectedCurrency} 的汇率 `;
    rateChart.update();
}

fetchCurrencies();
populateYearOptions();
updateChartButton.addEventListener('click', updateChart);

// 默认加载 USD 的汇率数据
currencySelect.value = 'USD';
updateChart();