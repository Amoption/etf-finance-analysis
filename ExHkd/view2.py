from django.http import JsonResponse
from django.shortcuts import render
from .models import HkdExchangeRate, Currency
from datetime import datetime

def get_currency_rate(request, currency_code):
    start_year = request.GET.get('start_year')
    end_year = request.GET.get('end_year')

    rates = HkdExchangeRate.objects.all().order_by('date')
    if start_year and end_year:
        start_date = datetime(int(start_year), 1, 1)
        end_date = datetime(int(end_year), 12, 31)
        rates = rates.filter(date__range=(start_date, end_date))

    dates = []
    rates_list = []
    for rate in rates:
        dates.append(rate.date.strftime('%Y-%m-%d'))
        rate_value = getattr(rate, currency_code, None)
        if rate_value is not None:
            rates_list.append(rate_value)
        else:
            rates_list.append(None)  # 确保数据完整性

    return JsonResponse({
        "dates": dates,
        "rates": rates_list
    })

def get_currencies(request):
    currencies = Currency.objects.all()
    currency_list = [{"code": currency.code, "name": currency.name} for currency in currencies]
    return JsonResponse(currency_list, safe=False)