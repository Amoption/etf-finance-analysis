from django.http import JsonResponse
import pandas as pd
from datetime import datetime, timedelta
import numpy as np

from fxfx.etf_data import etf_data, get_future_30_days_data  # 导入 get_future_30_days_data 函数
from fxfx.predict_etf import predict_etf


def predict_etf_re(request):
    try:
        # 从请求中获取前端传递的参数
        symbol = request.GET.get('symbol', '513000')  # 默认值可以根据实际情况设置
        start_time = request.GET.get('start_time', "2012-01-01")
        end_time = request.GET.get('end_time', "2025-01-01")
        days = int(request.GET.get('days', 30))  # 默认预测30天

        # 调用预测函数
        result = predict_etf(symbol, start_time, end_time, days)

        # 检查是否预测成功
        if 'error' in result[0]:
            return JsonResponse(result[0], safe=False, json_dumps_params={'ensure_ascii': False, 'indent': 4})

        # 获取预测的未来日期范围
        last_date = pd.to_datetime(end_time)
        future_dates = [last_date + timedelta(days=i) for i in range(1, days + 1)]
        future_dates_str = [date.strftime("%Y-%m-%d") for date in future_dates]

        # 获取未来时间段的实际涨跌幅和换手率数据
        actual_future_data = get_future_30_days_data(symbol, last_date.strftime("%Y-%m-%d"))

        # 提取预测的涨跌幅和换手率
        predicted_change_percentages = [item['change_percentage'] for item in result]
        predicted_turnover_rates = [item['turnover_rate'] for item in result]

        # 提取实际的涨跌幅和换手率
        actual_change_percentages = [item['change_percentage'] for item in actual_future_data]
        actual_turnover_rates = [item['turnover_rate'] for item in actual_future_data]

        # 构建结果字典
        response_data = {
            "dates": future_dates_str,
            "predicted_change_percentages": predicted_change_percentages,
            "actual_change_percentages": actual_change_percentages,
            "predicted_turnover_rates": predicted_turnover_rates,
            "actual_turnover_rates": actual_turnover_rates
        }

        # 遍历 response_data 中的数据，将 numpy.float32 转换为 float
        def convert_to_serializable(data):
            if isinstance(data, dict):
                return {key: convert_to_serializable(value) for key, value in data.items()}
            elif isinstance(data, list):
                return [convert_to_serializable(item) for item in data]
            elif isinstance(data, np.float32):
                return float(data)
            return data

        response_data = convert_to_serializable(response_data)

        return JsonResponse(response_data, safe=False, json_dumps_params={'ensure_ascii': False, 'indent': 4})

    except Exception as e:
        # 捕获所有异常并返回错误信息
        return JsonResponse({"error": str(e)}, safe=False, json_dumps_params={'ensure_ascii': False, 'indent': 4})