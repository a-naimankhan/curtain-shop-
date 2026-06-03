from django.db import models

class CurtainFabric(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название ткани")
    fabric_type = models.CharField(max_length=100, verbose_name="Тип ткани (например: Лён, Бархат, Шёлк)")
    color = models.CharField(max_length=100, verbose_name="Цвет")
    price_per_meter = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за погонный метр")
    image_url = models.URLField(max_length=500, blank=True, null=True, verbose_name="Ссылка на фото ткани")
    in_stock = models.BooleanField(default=True, verbose_name="В наличии")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    class Meta:
        verbose_name = "Ткань для штор"
        verbose_name_plural = "Ткани для штор"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.fabric_type}) — {self.price_per_meter} тг."

class CalculatorLog(models.Model):
    fabric = models.ForeignKey(CurtainFabric, on_delete=models.SET_NULL, null=True, verbose_name="Какую ткань выбрали")
    width = models.FloatField(verbose_name="Введенная ширина")
    height = models.FloatField(verbose_name="Введенная высота")
    calculated_at = models.DateTimeField(auto_now_add=True, verbose_name="Время расчета")

    class Meta:
        verbose_name = "Лог расчета"
        verbose_name_plural = "Логи расчетов"