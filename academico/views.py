from django.shortcuts import render
from .models import Persona

# Create your views here.

#Vistas basadas en funciones
def listar_personas(request):
    personas = Persona.objects.all()
    return render(request, 'personas/listar_personas.html', {'personas': personas})
#Vistas basadas en clases

