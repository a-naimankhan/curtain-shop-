from rest_framework import serializers
from .models import CurtainFabric, CalculatorLog


class CurtainFabricSerializer(serializers.ModelSerializer):
    class Meta:
        model = CurtainFabric
        fields = ['id', 'name', 'fabric_type', 'color', 'price_per_meter', 'image_url', 'in_stock', 'created_at']


class CalculatorLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = CalculatorLog
        fields = ['fabric', 'width', 'height', 'calculated_at']
