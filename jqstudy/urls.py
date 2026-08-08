# urls.py
from django.urls import path
from .views import my_view

urlpatterns = [
    path('', my_view, name='predict'),
    #path('end_price/', price_prediction, name='hg_prediction'),

]