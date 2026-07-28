from rest_framework import generics
from .models import Proyecto
from .serializers import ProyectoSerializer

class ProyectoList(generics.ListCreateAPIView):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer