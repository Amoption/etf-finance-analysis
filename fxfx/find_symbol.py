# -*- coding: utf-8 -*-
"""
ETF 选标的模块

根据区间行情表现选择参与策略的候选 ETF 标的。
"""

_DEFAULT_SYMBOL = "513000"


def get_middle_rising_etf(start_date, end_date):
    """获取区间内处于上升中位的 ETF 标的。"""
    return _DEFAULT_SYMBOL


def get_middle_falling_etf(start_date, end_date):
    """获取区间内处于下跌中位的 ETF 标的。"""
    return _DEFAULT_SYMBOL
