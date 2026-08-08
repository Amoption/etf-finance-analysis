
from django.core.paginator import Paginator
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import ETFInfoSerializer, ETFDataSerializer
from django.shortcuts import render
from datetime import datetime, timedelta
import pandas as pd

def etf_data_view(request):
    # 获取每个模型的数据
    etf_2012_2016 = ETF2012_2016.objects.all()
    etf_2017_2021 = ETF2017_2021.objects.all()
    etf_2022_2026 = ETF2022_2026.objects.all()

    # 提前查询 ETFInfo 数据，并存储在字典中
    etf_info_dict = {
        info.symbol: info.name for info in ETFInfo.objects.all()
    }

    # 为每个数据对象添加 ETF 名称属性
    for etf in etf_2012_2016:
        etf.name = etf_info_dict.get(etf.symbol, "未知名称")  # 使用字典获取名称，如果没有则显示“未知名称”

    for etf in etf_2017_2021:
        etf.name = etf_info_dict.get(etf.symbol, "未知名称")

    for etf in etf_2022_2026:
        etf.name = etf_info_dict.get(etf.symbol, "未知名称")

    # 分页处理
    paginator_2012_2016 = Paginator(etf_2012_2016, per_page=10)  # 每页显示 10 条数据
    paginator_2017_2021 = Paginator(etf_2017_2021, per_page=10)
    paginator_2022_2026 = Paginator(etf_2022_2026, per_page=10)

    # 获取当前页码（为每个时间段分配独立的分页参数）
    page_number_2012_2016 = request.GET.get('page_2012_2016', 1)  # 默认显示第一页
    page_number_2017_2021 = request.GET.get('page_2017_2021', 1)
    page_number_2022_2026 = request.GET.get('page_2022_2026', 1)

    # 获取当前页的数据
    page_obj_2012_2016 = paginator_2012_2016.get_page(page_number_2012_2016)
    page_obj_2017_2021 = paginator_2017_2021.get_page(page_number_2017_2021)
    page_obj_2022_2026 = paginator_2022_2026.get_page(page_number_2022_2026)

    # 将分页对象传递到模板
    context = {
        "page_obj_2012_2016": page_obj_2012_2016,
        "page_obj_2017_2021": page_obj_2017_2021,
        "page_obj_2022_2026": page_obj_2022_2026,
    }

    return render(request, "etf_data.html", context)


def get_etf_data(symbol, start_date=None, end_date=None):
    """获取指定symbol的历史数据，可选时间段"""
    data_1 = ETF2012_2016.objects.filter(symbol=symbol)
    data_2 = ETF2017_2021.objects.filter(symbol=symbol)
    data_3 = ETF2022_2026.objects.filter(symbol=symbol)

    if start_date and end_date:
        data_1 = data_1.filter(date__range=[start_date, end_date])
        data_2 = data_2.filter(date__range=[start_date, end_date])
        data_3 = data_3.filter(date__range=[start_date, end_date])

    data_1 = data_1.values('date', 'close_price')
    data_2 = data_2.values('date', 'close_price')
    data_3 = data_3.values('date', 'close_price')

    # 合并数据
    data = pd.DataFrame(list(data_1) + list(data_2) + list(data_3))

    # 确保日期列是 datetime 类型
    data['date'] = pd.to_datetime(data['date'])

    # 按日期排序
    data = data.sort_values(by='date')
    return data

def etf_price_chart(request):
    # 获取所有ETF的名称和中文名
    etf_info_list = ETFInfo.objects.all()
    etf_info = [(info.symbol, info.name) for info in etf_info_list]

    # 获取用户选择的ETF名称和时间段
    selected_symbol = request.GET.get('symbol')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    # 初始化数据
    chart_data = []

    if selected_symbol:
        # 获取对应名称
        name = ETFInfo.objects.filter(symbol=selected_symbol).first()
        name = name.name if name else "未知名称"

        # 获取数据
        data = get_etf_data(selected_symbol, start_date, end_date)
        dates = data['date'].dt.strftime('%Y-%m-%d').tolist()  # 日期格式化
        prices = data['close_price'].astype(float).tolist()  # 收盘价

        chart_data.append({
            'symbol': selected_symbol,
            'name': name,
            'dates': dates,
            'prices': prices
        })

    # 当前时间前20年
    current_date = datetime.now()
    min_date = (current_date - timedelta(days=20 * 365)).strftime('%Y-%m-%d')
    max_date = current_date.strftime('%Y-%m-%d')

    context = {
        'etf_info': etf_info,
        'selected_symbol': selected_symbol,
        'start_date': start_date,
        'end_date': end_date,
        'chart_data': chart_data,
        'min_date': min_date,
        'max_date': max_date,
    }
    return render(request, 'etf_price_chart.html', context)



class ETFQueryView(APIView):
    def get(self, request, symbol):
        try:
            # 查询 ETFInfo 获取名称
            etf_info = ETFInfo.objects.get(symbol=symbol)
            info_serializer = ETFInfoSerializer(etf_info)

            # 查询三个时间段的数据
            data_2012_2016 = ETF2012_2016.objects.filter(symbol=symbol)
            data_2017_2021 = ETF2017_2021.objects.filter(symbol=symbol)
            data_2022_2026 = ETF2022_2026.objects.filter(symbol=symbol)

            data_serializer_2012_2016 = ETFDataSerializer(data_2012_2016, many=True)
            data_serializer_2017_2021 = ETFDataSerializer(data_2017_2021, many=True)
            data_serializer_2022_2026 = ETFDataSerializer(data_2022_2026, many=True)

            response_data = {
                "info": info_serializer.data,
                "data_2012_2016": data_serializer_2012_2016.data,
                "data_2017_2021": data_serializer_2017_2021.data,
                "data_2022_2026": data_serializer_2022_2026.data,
            }

            return Response(response_data, status=status.HTTP_200_OK)
        except ETFInfo.DoesNotExist:
            return Response({"error": "Symbol not found"}, status=status.HTTP_404_NOT_FOUND)

class ETFNamesView(APIView):
    def get(self, request):
        etf_list = ETFInfo.objects.all().values('symbol', 'name')
        return Response(etf_list)


from django.http import JsonResponse
from .models import ETF2012_2016, ETF2017_2021, ETF2022_2026, ETFInfo

def get_etf_chart(request):
    symbol = request.GET.get('symbol')
    if not symbol:
        return JsonResponse({'error': 'Missing symbol parameter'}, status=400)

    name = ETFInfo.objects.filter(symbol=symbol).first()
    name = name.name if name else "未知名称"

    data = get_etf_data(symbol)
    dates = data['date'].dt.strftime('%Y-%m-%d').tolist()  # 日期格式化为 ISO 标准格式
    prices = data['close_price'].astype(float).tolist()  # 收盘价

    result = {
        'symbol': symbol,
        'name': name,
        'dates': dates,
        'prices': prices
    }
    return JsonResponse(result)


def my_view(request):
    return render(request, "index.html")

def query_ETF(request):
    return render(request, "Q_ETF.html")

def Ex(request):
    return render(request, "exchange.html")