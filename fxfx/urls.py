from django.urls import path

from .view0 import get_etf_list,get_etf_data
from .view2 import get_etf_data2
from .view3 import get_etf_data3
from .view4 import get_etf_data4
from .views import fxfx, get_grid3, get_grid2, get_grid, get_ai,change_turn_ai
from .view5 import predict_etf_re
urlpatterns = [
    path('get_etf_list/', get_etf_list, name='get_etf_list'),
    path('get_etf_data/', get_etf_data, name='get_etf_data'),
    path('get_etf_data2/', get_etf_data2, name='get_etf_data2'),
    path('get_etf_data3/', get_etf_data3, name='get_etf_data3'),
    path('get_etf_data4/', get_etf_data4, name='get_etf_data4'),
    path('get_etf_data5/', predict_etf_re, name='predict_etf_re'),
    path('etf_graid/', get_grid, name='etf_graid'),
    path('etf_graid2/', get_grid2, name='etf_graid2'),
    path('etf_graid3/', get_grid3, name='etf_graid3'),
    path('etf_ai/', get_ai, name='etf_ai'),
    path('etf2_ai/', change_turn_ai, name='etf2_ai'),
    path('', fxfx, name='fxfx'),
]