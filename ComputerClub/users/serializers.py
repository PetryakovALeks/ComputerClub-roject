from rest_framework import serializers
from .models import CustomUser

class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        # Указываем, какие поля отдавать фронтенду (пароль скрываем ради безопасности!)
        fields = ['id', 'username', 'phone_number', 'balance', 'role', 'birth_date']