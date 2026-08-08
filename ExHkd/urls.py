# urls.py
from django.urls import path
from .views import Exhkd, predict_Ex_h
from .view2 import  get_currency_rate,  get_currencies
from .view3 import predict_Ex_hkd_re

urlpatterns = [
    path('', Exhkd, name='港币汇率'),
    path('rates/<str:currency_code>/', get_currency_rate, name='get_currency_rate'),
    path('currencies/', get_currencies, name='get_currencies'),
    path('predict_Ex_hkd_re/', predict_Ex_hkd_re, name='predict_Ex_hkd_re'),
    path('predict_Ex_hkd/', predict_Ex_h, name='predict_Ex_h'),
]