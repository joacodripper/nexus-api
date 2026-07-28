from django.urls import path
from .views import ProyectoList

urlpatterns = [
    path('proyectos/', ProyectoList.as_view(), name='lista-proyectos'),
]