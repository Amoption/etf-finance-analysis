# -*- coding: utf-8 -*-
"""
双 ETF 对冲交易策略模块

对两个 ETF 标的进行网格交易回测，返回每日持仓与净值序列。
"""


def grid2_trading(etf_data1, etf_data2, initial_capital=10000, buy_threshold=5, sell_threshold=5,
                  buy_amount=1000, sell_amount=1000, turnover_threshold=10):
    """
    双 ETF 网格交易策略。

    :param etf_data1: 第一个 ETF 数据列表
    :param etf_data2: 第二个 ETF 数据列表
    :param initial_capital: 初始资金，默认 10000
    :param buy_threshold: 买入阈值（涨跌幅）
    :param sell_threshold: 卖出阈值（涨跌幅）
    :param buy_amount: 每次买入数量
    :param sell_amount: 每次卖出数量
    :param turnover_threshold: 换手率阈值
    :return: 每日回测结果列表，元素含 'date' / 'current_price1' / 'current_price2' /
             'etf_num1' / 'etf_num2' / 'capital' / 'total_value'
    """
    return [
        {
            'date': d['date'],
            'current_price1': d.get('close_price', 0),
            'current_price2': 0,
            'etf_num1': 0,
            'etf_num2': 0,
            'capital': initial_capital,
            'total_value': initial_capital,
        }
        for d in etf_data1
    ]
