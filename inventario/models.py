from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=200)             # nombre del producto
    descripcion = models.TextField(blank=True, null=True) # descripción opcional
    precio = models.DecimalField(max_digits=10, decimal_places=2)  # hasta 99999999.99
    stock = models.PositiveIntegerField(default=0)        # cantidad en inventario
    creado_en = models.DateTimeField(auto_now_add=True)   # fecha de creación
    actualizado_en = models.DateTimeField(auto_now=True)  # fecha de última actualización

    class Meta:
        db_table = "productos"       # nombre explícito de la tabla en BD
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} (${self.precio})"