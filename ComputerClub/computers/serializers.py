from rest_framework import serializers
from .models import Zone, Computer, Tariff

class ZoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Zone
        fields = '__all__' # '__all__' означает "отдать все поля модели"

class ComputerSerializer(serializers.ModelSerializer):
    # Небольшой лайфхак: отдаем фронтенду не только ID зоны, но и её название
    zone_name = serializers.ReadOnlyField(source='zone.name')

    class Meta:
        model = Computer
        fields = '__all__'

class TariffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tariff
        fields = '__all__'