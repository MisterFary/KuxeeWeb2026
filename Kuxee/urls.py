"""
URL configuration for Kuxee project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('usuarios.urls')),
]

# Permite cargar imágenes y archivos multimedia en modo desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


# Manejador personalizado para Error 404 (rutas inexistentes)
def pagina_no_encontrada(request, exception):
    return render(request, '404.html', status=404)


handler404 = 'Kuxee.urls.pagina_no_encontrada'