from django.contrib import admin
from .models import CurtainFabric , CalculatorLog


@admin.register(CurtainFabric)
class CurtainFabricAdmin(admin.ModelAdmin):

    list_display = ('id', 'name', 'fabric_type', 'color', 'price_per_meter', 'in_stock')

    list_editable = ('price_per_meter', 'in_stock')

    search_fields = ('name', 'fabric_type', 'color')

    list_filter = ('fabric_type', 'in_stock')

    list_per_page = 20


@admin.register(CalculatorLog)
class CalculatorLogAdmin(admin.ModelAdmin):
    list_display = ('calculated_at', 'fabric', 'width', 'height')
    readonly_fields = ('calculated_at', 'fabric', 'width', 'height')