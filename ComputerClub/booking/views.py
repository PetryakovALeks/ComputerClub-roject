from django.shortcuts import render

from rest_framework import viewsets
from .models import GameSession, Transaction
from .serializers import GameSessionSerializer, TransactionSerializer

class GameSessionViewSet(viewsets.ModelViewSet):
    queryset = GameSession.objects.all()
    serializer_class = GameSessionSerializer

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer