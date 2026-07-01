from os.path import exists
from django.core.exceptions import ValidationError

from django.db import models

class Rol(models.Model):
    ROLES = (
        ('1', 'Docente'),
        ('2', 'Estudiante'),
        ('3', 'Administrador'),
    )

    nombre = models.CharField(max_length=50, choices=ROLES, unique=True)

    def __str__(self):
        return self.get_nombre_display()

class Persona(models.Model):
    cedula = models.CharField(max_length=10, blank=True, null=True)
    nombre = models.CharField(max_length=100)
    apellido1 = models.CharField(max_length=100)
    apellido2 = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} - {self.rol}"

    def clean(self):
        pass

class ActividadExtraCurricular(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre


class Inscripcion(models.Model):
    estudiante = models.ForeignKey(Persona, on_delete=models.CASCADE)
    actividad = models.ForeignKey(ActividadExtraCurricular, on_delete=models.CASCADE)

    fecha_inscripcion = models.DateField(auto_now_add=True)


    # Decirle al sistema como se muestra el objeto
    def __str__(self):
        return f"{self.estudiante} - {self.actividad}"
    #
    # # Metodo para guardar los datos
    # def save(self):
    #     pass
    #
    # # Elimina los objetos en la base de datos
    # def delete(self):
    #     pass

    # Realizar las reglas de negocios y las validaciones
    def clean(self):
        total = Inscripcion.objects.filter(estudiante = self.estudiante).count()
        if total >= 2 and self.pk is None:
            raise ValidationError("El estudiante no se puede inscribirse en máximo 2 actividades")
        # print(total)

        #Validar que el estudiante no se inscriba en actividades repetidas
        existe = Inscripcion.objects.filter(estudiante = self.estudiante, actividad = self.actividad).exclude(pk=self.pk).exists()

        if existe:
            raise ValidationError(f"El estudiante ya se encuentra inscrito en esta actividad: {self.estudiante}")







# Create your models here.
