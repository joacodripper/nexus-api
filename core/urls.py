from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Conectamos las URLs de nuestra nueva aplicación
    path('api/', include('workspace.urls')), 
]