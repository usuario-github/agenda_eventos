from django.db import models


class Categoria(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        ordering = ["nombre"]
        verbose_name = "categoría"
        verbose_name_plural = "categorías"

    def __str__(self):
        return self.nombre


class Evento(models.Model):
    titulo = models.CharField(max_length=120)
    descripcion = models.TextField()
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="eventos",
    )
    fecha_inicio = models.DateTimeField()
    lugar = models.CharField(max_length=150)
    cupo = models.PositiveIntegerField(default=50)
    imagen = models.ImageField(upload_to="eventos/", blank=True)
    publicado = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["fecha_inicio"]

    def __str__(self):
        return self.titulo
