from django.urls import path
from .views import exchange_yuan_chart

urlpatterns = [
    path('Exyuan/', exchange_yuan_chart, name='exchange-chart'),
]