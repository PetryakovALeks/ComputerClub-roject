from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from computers.models import Computer, Tariff

class GameSession(models.Model):
    # Используем settings.AUTH_USER_MODEL для связи с CustomUser, чтобы не было ошибок импорта
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sessions', verbose_name="Клиент")
    computer = models.ForeignKey(Computer, on_delete=models.PROTECT, related_name='sessions', verbose_name="Компьютер")
    tariff = models.ForeignKey(Tariff, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Тариф")
    
    start_time = models.DateTimeField(auto_now_add=True, verbose_name="Время начала")
    end_time = models.DateTimeField(null=True, blank=True, verbose_name="Время окончания")
    is_active = models.BooleanField(default=True, verbose_name="Сессия активна")
    total_cost = models.DecimalField(max_digits=8, decimal_places=2, default=0.00, verbose_name="Списано средств")

    class Meta:
        verbose_name = "Игровая сессия"
        verbose_name_plural = "Игровые сессии"

    def __str__(self):
        return f"Сессия {self.id}: {self.user.username} за {self.computer.name}"

class Transaction(models.Model):
    class TransactionType(models.TextChoices):
        DEPOSIT = 'DEPOSIT', 'Пополнение'
        PAYMENT = 'PAYMENT', 'Оплата сессии'
        REFUND = 'REFUND', 'Возврат'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='transactions')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сумма")
    transaction_type = models.CharField(max_length=20, choices=TransactionType.choices, verbose_name="Тип")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время")
    comment = models.CharField(max_length=255, blank=True, verbose_name="Комментарий")

    class Meta:
        verbose_name = "Транзакция"
        verbose_name_plural = "Транзакции"
        ordering = ['-created_at'] # Новые транзакции всегда сверху

    def __str__(self):
        sign = "+" if self.amount > 0 else ""
        return f"{self.user.username} | {sign}{self.amount} руб. ({self.get_transaction_type_display()})"