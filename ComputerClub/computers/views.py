from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Zone, Computer, Tariff
from .serializers import ZoneSerializer, ComputerSerializer, TariffSerializer

class ZoneViewSet(viewsets.ModelViewSet):
    queryset = Zone.objects.all()
    serializer_class = ZoneSerializer

class ComputerViewSet(viewsets.ModelViewSet):
    queryset = Computer.objects.all()
    serializer_class = ComputerSerializer

class TariffViewSet(viewsets.ModelViewSet):
    queryset = Tariff.objects.all()
    serializer_class = TariffSerializer