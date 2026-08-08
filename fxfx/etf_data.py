from ETF.models import ETF2022_2026, ETF2017_2021, ETF2012_2016, ETFInfo
from datetime import datetime, timedelta
from .get_ExRate import calculate_weighted_depreciation, calculate_currency_depreciation

def etf_data(symbol, start_date, end_date):
    etf_data1 = ETF2012_2016.objects.filter(
        symbol=symbol,
        date__range=[start_date, end_date]
    ).order_by('date')

    etf_data2 = ETF2017_2021.objects.filter(
        symbol=symbol,
        date__range=[start_date, end_date]
    ).order_by('date')

    etf_data3 = ETF2022_2026.objects.filter(
        symbol=symbol,
        date__range=[start_date, end_date]
    ).order_by('date')

    etf_data = list(etf_data1) + list(etf_data2) + list(etf_data3)
    etf_data.sort(key=lambda x: x.date)  # 按日期排序

    data_list = [
        {
            'date': str(item.date),
            'close_price': float(item.close_price),
            'change_percentage': float(item.change_percentage),
            'turnover_rate': float(item.turnover_rate)  # 添加换手率数据
        } for item in etf_data
    ]
    return data_list

def calculate_average_change_percentage(start_date, end_date):
    # 从 ETFInfo 模型获取所有的 ETF symbol
    all_symbols = ETFInfo.objects.values_list('symbol', flat=True)
    result = {}

    for symbol in all_symbols:
        # 调用 etf_data 函数获取指定 ETF 在指定时间范围的数据
        data = etf_data(symbol, start_date, end_date)
        if data:
            # 提取涨跌幅数据
            change_percentages = [d['change_percentage'] for d in data]
            # 计算平均涨跌幅
            average = sum(change_percentages) / len(change_percentages)
        else:
            average = 0
        result[symbol] = average

    return result

def get_future_30_days_data(symbol, start_date):
    """
    获取未来30天的涨跌幅和换手率数据，如果数据缺失则用前一天的数据补齐。
    :param symbol: ETF的symbol
    :param start_date: 起始日期（字符串格式，如"2024-01-02"）
    :return: 包含未来30天的涨跌幅和换手率的列表
    """
    # 将字符串日期转换为日期对象
    start_date_obj = datetime.strptime(start_date, "%Y-%m-%d")
    end_date_obj = start_date_obj + timedelta(days=30)

    # 获取指定日期范围内的ETF数据
    etf_data_list = etf_data(symbol, start_date, end_date_obj.strftime("%Y-%m-%d"))

    # 创建一个日期范围，从起始日期到30天后的日期
    date_range = [start_date_obj + timedelta(days=i) for i in range(30)]

    # 初始化结果列表
    result = []

    # 遍历日期范围，填充数据
    for date_obj in date_range:
        date_str = date_obj.strftime("%Y-%m-%d")
        # 查找当天的数据
        daily_data = next((item for item in etf_data_list if item['date'] == date_str), None)
        if daily_data:
            result.append({
                'date': date_str,
                'change_percentage': daily_data['change_percentage'],
                'turnover_rate': daily_data['turnover_rate']
            })
        elif result:  # 如果当天没有数据，使用前一天的数据
            last_data = result[-1]
            result.append({
                'date': date_str,
                'change_percentage': last_data['change_percentage'],
                'turnover_rate': last_data['turnover_rate']
            })
        else:  # 如果没有前一天的数据，初始化为0
            result.append({
                'date': date_str,
                'change_percentage': 0.0,
                'turnover_rate': 0.0
            })

    return result