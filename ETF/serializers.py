from rest_framework import serializers
from .models import ETFInfo, ETF2012_2016, ETF2017_2021, ETF2022_2026

class ETFInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ETFInfo
        fields = "__all__"

class ETFDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = ETF2012_2016  # 或其他模型
        model = ETF2017_2021
        model=  ETF2022_2026
        fields = "__all__"