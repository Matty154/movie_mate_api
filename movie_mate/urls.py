from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from filmy.views import FilmViewSet

# Tworzymy router i rejestrujemy nasze viewsety
router = DefaultRouter()
router.register(r'filmy', FilmViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    
    # Router automatycznie tworzy ścieżki (api/filmy/, api/filmy/1/ itd.)
    path('api/', include(router.urls)),
]