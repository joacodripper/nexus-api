from django.contrib import admin
from django.urls import path
from django.http import JsonResponse

def prueba_api(request):
    return JsonResponse({
        "mensaje": "¡Conexión exitosa! El backend en Render está hablando con el frontend.",
        "status": "ok"
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/prueba/', prueba_api),
]