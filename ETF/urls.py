from django.urls import path

from ETF.views import ETFNamesView, ETFQueryView, etf_data_view, my_view, query_ETF, etf_price_chart, \
    get_etf_chart, Ex

urlpatterns = [
    path('api/etf/<str:symbol>/', ETFQueryView.as_view(), name='etf-query'),
    path('api/etf-names/', ETFNamesView.as_view(), name='etf-names'),
    path('api/get_etf_chart/', get_etf_chart, name='get_etf_chart'),
    path('etf_data/', etf_data_view, name='etf_data'),
    path('etf_price_chart/', etf_price_chart, name='etf_price_chart'),
    path('', my_view, name='index'),
    path('Ex/', Ex, name='Ex'),
    path('Q_ETF/', query_ETF, name='Query-ETF'),
]