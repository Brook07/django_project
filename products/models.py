from django.db import models

class Product(models.Model):
    # Declare the default manager explicitly for static type checkers.
    objects = models.Manager()
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.CharField(
        max_length=255,
        default="products/images/placeholder.jpg",
        help_text="Static path inside products/static/, for example products/images/pen.jpg",
    )

    def __str__(self):
        return self.name
