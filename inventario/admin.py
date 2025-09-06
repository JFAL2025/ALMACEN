from django.contrib import admin
from .models import Producto

# Registra el modelo Producto en el admin de Django
admin.site.register(Producto)