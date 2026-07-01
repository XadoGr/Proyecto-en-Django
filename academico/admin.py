from django.contrib import admin
from .models import Persona, Rol, ActividadExtraCurricular, Inscripcion

# Register your models here.
admin.site.register(Persona)
admin.site.register(Rol)
admin.site.register(ActividadExtraCurricular)
admin.site.register(Inscripcion)