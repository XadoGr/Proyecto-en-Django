from django.urls import path
from . import views

#"Rutas: El nombre de la ruta (URL), La fucnion que proviene del views,
#Como llamar a esa ruta desde las plantillas (templates)
urlpatterns = [
    path('personas/', views.listar_personas, name='listar_personas'),
]


