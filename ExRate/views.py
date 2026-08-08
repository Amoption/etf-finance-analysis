from django.shortcuts import render
from .models import YuanExchange, Currency_name
import json
from datetime import datetime, timedelta

def exchange_yuan_chart(request):
    # 获取所有汇率数据并按日期排序
    exchange_data = YuanExchange.objects.all().order_by("date")

    # 获取货币名称映射
    currency_names = {cn.code: cn.name for cn in Currency_name.objects.all()}

    # 定义货币分组
    currency_groups = [
        ["usd", "eur", "jpy", "hkd", "gbp"],  # 第1组
        ["aud", "nzd", "sgd", "chf", "cad"],  # 第2组
        ["myr", "rub", "zar", "dkk", "aed"],  # 第3组
        ["sar", "huf", "pln", "krw", "sek"],  # 第4组
        ["nok", "lila", "mxn", "thb", "mop"],  # 第5组
        ["usd", "eur", "jpy", "hkd", "gbp"]   # 第6组（示例，可根据需要调整）
    ]

    # 将数据转换为以日期为键的字典，提高查找效率
    data_dict = {data.date: data for data in exchange_data}

    # 获取数据的起始和结束日期
    if data_dict:
        start_date = min(data_dict.keys())
        end_date = max(data_dict.keys())

        all_dates = []
        current_date = start_date
        while current_date <= end_date:
            all_dates.append(str(current_date))
            current_date += timedelta(days=1)
    else:
        all_dates = []

    # 为每组货币生成数据
    group_data = []
    for group in currency_groups:
        group_currency_data = {currency: [] for currency in group}
        for date in all_dates:
            data = data_dict.get(datetime.strptime(date, "%Y-%m-%d").date())
            if data:
                for currency in group:
                    value = getattr(data, currency)
                    group_currency_data[currency].append(float(value) if value is not None else None)
            else:
                for currency in group:
                    group_currency_data[currency].append(None)
        group_data.append(group_currency_data)

    # 将货币代码和中文名称一起传递到模板
    currency_groups_display = [
        [{"code": currency, "name": currency_names.get(currency, "")} for currency in group]
        for group in currency_groups
    ]

    context = {
        "dates": json.dumps(all_dates),
        "group_data": json.dumps(group_data),
        "currency_groups": json.dumps(currency_groups_display),  # 传递货币代码和中文名称
        "range": range(len(currency_groups))  # 添加 range 对象
    }

    return render(request, "exchange_yuan_chart.html", context)