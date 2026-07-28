from django.contrib import admin
from .models import Proyecto

# Le decimos a Django que registre nuestra tabla en el panel
admin.site.register(Proyecto)