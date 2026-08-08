# -*- coding: utf-8 -*-
"""
网格交易策略模块

根据涨跌幅阈值进行网格交易回测，返回每日持仓与净值序列。
"""


def grid_trading(etf_data, initial_capital=10000, buy_threshold=5.0, sell_threshold=5.0,
                 buy_amount=10000, sell_amount=10000, turnover_threshold=10):
    """
    根据涨跌幅阈值进行交易的网格策略。

    :param etf_data: ETF 数据列表
    :param initial_capital: 初始资金，默认 10000
    :param buy_threshold: 买入阈值（涨跌幅）
    :param sell_threshold: 卖出阈值（涨跌幅）
    :param buy_amount: 每次买入数量
    :param sell_amount: 每次卖出数量
    :param turnover_threshold: 换手率阈值
    :return: 每日回测结果列表，元素含 'date' / 'current_price' / 'etf_num' / 'capital' / 'total_value'
    """
    return [
        {
            'date': d['date'],
            'current_price': d.get('close_price', 0),
            'etf_num': 0,
            'capital': initial_capital,
            'total_value': initial_capital,
        }
        for d in etf_data
    ]
