from django.db import models

from products.models import Product


class CartItem(models.Model):
    # Declare the default manager explicitly for static type checkers.
    objects = models.Manager()
    session_key = models.CharField(max_length=40, db_index=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("session_key", "product")

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
