from django.db import models

# Create your models here.
from django.db import models

class Zone(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название зала")
    description = models.TextField(blank=True, verbose_name="Описание")
    base_price_per_hour = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Базовая цена в час")

    class Meta:
        verbose_name = "Игровой зал"
        verbose_name_plural = "Игровые залы"

    def __str__(self):
        return self.name

class Computer(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Свободен'
        OCCUPIED = 'OCCUPIED', 'Занят'
        MAINTENANCE = 'MAINTENANCE', 'Обслуживание'

    name = models.CharField(max_length=50, unique=True, verbose_name="Имя/Номер ПК")
    # Связь "один-ко-многим": у одной зоны много ПК
    zone = models.ForeignKey(Zone, on_delete=models.PROTECT, related_name='computers', verbose_name="Зал")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.AVAILABLE, verbose_name="Статус")
    mac_address = models.CharField(max_length=17, blank=True, null=True, verbose_name="MAC-адрес")
    specs = models.TextField(blank=True, verbose_name="Характеристики")

    class Meta:
        verbose_name = "Компьютер"
        verbose_name_plural = "Компьютеры"

    def __str__(self):
        return f"{self.name} ({self.zone.name}) - {self.get_status_display()}"

class Tariff(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название тарифа")
    zone = models.ForeignKey(Zone, on_delete=models.CASCADE, related_name='tariffs', verbose_name="Для зала")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Стоимость")
    duration_minutes = models.PositiveIntegerField(verbose_name="Длительность (в минутах)")
    is_active = models.BooleanField(default=True, verbose_name="Активен")

    class Meta:
        verbose_name = "Тариф"
        verbose_name_plural = "Тарифы"

    def __str__(self):
        return f"{self.name} - {self.price} руб. ({self.duration_minutes} мин.)"