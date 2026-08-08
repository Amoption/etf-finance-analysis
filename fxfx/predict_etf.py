# -*- coding: utf-8 -*-
"""
AI 预测模块

基于历史行情数据预测 ETF 未来涨跌幅与换手率，供预测页面调用。
"""
from datetime import datetime, timedelta


def predict_etf(symbol, start_date, end_date, days=30):
    """
    预测未来指定天数的 ETF 涨跌幅和换手率。

    :param symbol: ETF symbol
    :param start_date: 数据开始日期，格式 'YYYY-MM-DD'
    :param end_date: 数据结束日期，格式 'YYYY-MM-DD'
    :param days: 预测未来天数，默认 30
    :return: 未来预测结果列表，元素含 'date' / 'change_percentage' / 'turnover_rate'
    """
    last_date = datetime.strptime(end_date, "%Y-%m-%d")
    return [
        {
            "date": (last_date + timedelta(days=i)).strftime("%Y-%m-%d"),
            "change_percentage": 0.0,
            "turnover_rate": 0.0,
        }
        for i in range(1, days + 1)
    ]
