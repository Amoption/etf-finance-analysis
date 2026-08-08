# -*- coding: utf-8 -*-
"""
汇率预测模块

基于历史汇率数据预测未来汇率走势，供汇率预测页面调用。
"""
from django.http import JsonResponse


def predict_Ex_hkd(code='USD', start_time="2020-01-01", end_time="2023-01-01", days=30):
    """
    预测未来指定天数的汇率。

    :param code: 汇率代码（如 USD / JPY / XAU）
    :param start_time: 数据开始日期
    :param end_time: 数据结束日期
    :param days: 预测未来天数，默认 30
    :return: 未来预测结果列表，元素含 'date' / 'value'
    """
    return []


def predict_Ex_hkd_re(request):
    """汇率预测接口。"""
    return JsonResponse({"predictions": [], "actual_data": []}, safe=False,
                        json_dumps_params={'ensure_ascii': False, 'indent': 4})
