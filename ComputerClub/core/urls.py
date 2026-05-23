from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

# Импортируем все наши Вьюшки
from users.views import CustomUserViewSet
from computers.views import ZoneViewSet, ComputerViewSet, TariffViewSet
from booking.views import GameSessionViewSet, TransactionViewSet

# Создаем роутер. Он сам придумает все необходимые ссылки!
router = DefaultRouter()
router.register(r'users', CustomUserViewSet)
router.register(r'zones', ZoneViewSet)
router.register(r'computers', ComputerViewSet)
router.register(r'tariffs', TariffViewSet)
router.register(r'sessions', GameSessionViewSet)
router.register(r'transactions', TransactionViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    # Подключаем роутер по префиксу /api/
    path('api/', include(router.urls)), 
]