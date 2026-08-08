from django.http import JsonResponse

from ExHkd.view3 import predict_Ex_hkd
from fxfx.caluate_Ex import calculate_correlation2
from fxfx.caluate_turnover import calculate_correlation
from fxfx.etf_data import etf_data, get_future_30_days_data
from fxfx.get_ExRate import get_future_30_days_exchange_rate

from ETF.models import ETFInfo  # 导入ETFInfo模型
import numpy as np

# 辅助函数：将数据中的 float32 转换为 float
from fxfx.predict_etf import predict_etf


def convert_to_serializable(data):
    if isinstance(data, dict):
        return {key: convert_to_serializable(value) for key, value in data.items()}
    elif isinstance(data, list):
        return [convert_to_serializable(item) for item in data]
    elif isinstance(data, np.float32):
        return float(data)
    return data

# 修改后的函数：根据ETF的symbol从数据库获取对应的汇率code
def get_currency_code_for_etf(symbol):
    try:
        # 从ETFInfo模型中查询对应的汇率code
        etf_info = ETFInfo.objects.get(symbol=symbol)
        return etf_info.code if etf_info.code else "HKD"  # 如果没有找到对应的货币代码，则默认返回HKD
    except ETFInfo.DoesNotExist:
        # 如果没有找到对应的ETF信息，则默认返回HKD
        return "HKD"

def get_etf_data4(request):
    # 从请求中获取前端传递的参数
    symbol = request.GET.get('symbol', '513000')  # 默认值可以根据实际情况设置
    start_time = request.GET.get('start_time', "2012-01-01")
    end_time = request.GET.get('end_time', "2024-01-01")
    days = int(request.GET.get('days', 30))  # 默认预测30天

    # 根据ETF的symbol从数据库获取对应的汇率code
    code = get_currency_code_for_etf(symbol)

    # 预测未来指定天数的ETF涨跌幅和换手率
    etf_predictions = predict_etf(symbol, start_time, end_time, days)

    # 获取未来指定天数的汇率预测数据
    predict_Ex_hkd_data = predict_Ex_hkd(code, start_time, end_time, days)

    # 计算相关性
    turnover_xs = calculate_correlation(symbol, start_time, end_time)
    Ex_xs = calculate_correlation2(symbol, start_time, end_time)

    # 获取未来指定天数的ETF数据
    data = get_future_30_days_data(symbol, end_time)

    # 获取未来30天的历史汇率数据
    exchange_rate_data = get_future_30_days_exchange_rate(symbol, end_time)

    # 计算实际汇率增贬值
    depreciation_list = calculate_depreciation(exchange_rate_data, code)

    # 计算预测汇率的增贬值
    predicted_depreciation_list = calculate_predicted_depreciation(predict_Ex_hkd_data, code)

    # 使用预测的涨跌幅替换历史数据中的涨跌幅
    adjusted_data = []
    for i, daily_data in enumerate(data):
        if i < len(predict_Ex_hkd_data) and i < len(etf_predictions):
            actual_change_percentage = daily_data['change_percentage']  # 实际的涨跌幅
            predicted_change_percentage = etf_predictions[i]['change_percentage']  # 预测的涨跌幅
            actual_turnover_rate = daily_data['turnover_rate']  # 实际的换手率
            predicted_turnover_rate = etf_predictions[i]['turnover_rate']  # 预测的换手率
            actual_depreciation = depreciation_list[i] if i < len(depreciation_list) else 0  # 实际的汇率增贬值
            predicted_depreciation = predicted_depreciation_list[i] if i < len(predicted_depreciation_list) else 0  # 预测的汇率增贬值

            # 计算标准涨跌幅
            standard_change_percentage = (
                actual_change_percentage +
                actual_depreciation * Ex_xs +
                actual_turnover_rate * turnover_xs
            )

            # 计算调整之后的涨跌幅
            adjusted_change_percentage = (
                predicted_change_percentage +
                predicted_turnover_rate * turnover_xs +
                predicted_depreciation * Ex_xs
            )

            adjusted_data.append({
                'date': daily_data['date'],
                'actual_change_percentage': actual_change_percentage,  # 实际的涨跌幅
                'predicted_change_percentage': predicted_change_percentage,  # 预测的涨跌幅
                'standard_change_percentage': standard_change_percentage,  # 标准涨跌幅
                'adjusted_change_percentage': adjusted_change_percentage  # 调整之后的涨跌幅
            })

    # 转换数据以确保可序列化
    response_data = {
        'adjusted_data': adjusted_data
    }
    response_data = convert_to_serializable(response_data)

    return JsonResponse(response_data)

def calculate_depreciation(exchange_rate_data, code):
    """
    计算实际汇率增贬值百分比。
    :param exchange_rate_data: 包含历史汇率数据
    :param code: 汇率代码
    :return: 包含汇率增贬值百分比的列表
    """
    depreciation_list = []
    for i in range(1, len(exchange_rate_data)):
        current_rate = exchange_rate_data[i - 1][code]
        next_rate = exchange_rate_data[i][code]
        if current_rate != 0:
            depreciation = ((next_rate - current_rate) / current_rate) * 100  # 转换为百分比
        else:
            depreciation = 0
        depreciation_list.append(depreciation)
    return depreciation_list

def calculate_predicted_depreciation(predicted_exchange_rate_data, code):
    """
    计算预测汇率的增贬值百分比。
    :param predicted_exchange_rate_data: 包含预测汇率数据
    :param code: 汇率代码
    :return: 包含预测汇率增贬值百分比的列表
    """
    predicted_depreciation_list = []
    for i in range(1, len(predicted_exchange_rate_data)):
        current_rate = predicted_exchange_rate_data[i - 1]['value']
        next_rate = predicted_exchange_rate_data[i]['value']
        if current_rate != 0:
            depreciation = ((next_rate - current_rate) / current_rate) * 100  # 转换为百分比
        else:
            depreciation = 0
        predicted_depreciation_list.append(depreciation)
    return predicted_depreciation_list