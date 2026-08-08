from datetime import datetime, timedelta
from django.shortcuts import render
from django.http import JsonResponse
from ETF.models import ETF2022_2026, ETF2017_2021, ETF2012_2016, ETFInfo
from .adjust_per import calculate_segmented_adjustment
from .caluate_Ex import calculate_correlation2
from .caluate_turnover import calculate_correlation

from .griad import grid_trading
from .get_ExRate import get_exchange_rate_for_etf, calculate_currency_depreciation

from .etf_data import etf_data
from .griad3 import grid3_trading

def get_etf_data3(request):
    symbol = request.GET.get('symbol')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    buy_threshold = float(request.GET.get('buy_threshold', 0.05))  # 默认值为0.05
    sell_threshold = float(request.GET.get('sell_threshold', 0.05))  # 默认值为0.05
    buy_amount = float(request.GET.get('buy_amount', 1000))  # 默认值为1000
    sell_amount = float(request.GET.get('sell_amount', 1000))  # 默认值为1000
    initial_capital = float(request.GET.get('initial_capital', 10000))
    if not symbol:
        return JsonResponse({"error": "Symbol is required"}, status=400)

    # 获取ETF数据
    data_list = etf_data(symbol, start_date, end_date)

    if not data_list:
        return JsonResponse({"error": "No data found for the given symbol and date range"}, status=404)

    # 调用网格交易策略
    results = grid_trading(data_list, initial_capital, buy_threshold, sell_threshold, buy_amount, sell_amount)
    dates = [item['date'] for item in results]
    total_values = [item['total_value'] for item in results]

    # 获取汇率数据
    exchange_rates = get_exchange_rate_for_etf(symbol, start_date, end_date)

    # 提取换手率数据
    turnover_rates = [item['turnover_rate'] for item in data_list]

    results2=grid3_trading(data_list, initial_capital, buy_threshold, sell_threshold, buy_amount, sell_amount)
    total2_values = [item['total_value'] for item in results2]
    adjusted_total_values=calculate_segmented_adjustment(symbol, start_date, end_date, total2_values)


    turnover_xs = calculate_correlation(symbol, start_date, end_date)
    Ex_xs = calculate_correlation2(symbol, start_date, end_date)
    dropEx_total_values=[i+i*Ex_xs+i*turnover_xs for i in total_values]
    return JsonResponse({
        'dates': dates,
        'total_values': total_values,
        'adjusted_total_values': adjusted_total_values,
        'exchange_rates': exchange_rates,
        'turnover_rates': turnover_rates,  # 添加换手率数据到返回结果
        'dropEx_total_values':dropEx_total_values
    })



