# webapp/models.py
from django.db import models

class Proyecto(models.Model):
    """Modelo para representar un proyecto en un portafolio."""
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='proyectos/', blank=True, null=True)
    url_demo = models.URLField(max_length=200, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    destacado = models.BooleanField(default=False)

    class Meta:
        ordering = ['-fecha_creacion']  # Ordena los más recientes primero
        verbose_name_plural = "Proyectos"

    def __str__(self):
        return self.titulo