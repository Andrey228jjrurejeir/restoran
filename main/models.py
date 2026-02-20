from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва")
    description = models.TextField(blank=True, verbose_name="Опис")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Ціна")
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    is_sale = models.BooleanField(default=False, verbose_name="Акція ")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name