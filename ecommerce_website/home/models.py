from django.db import models

# Create your models here.
class HomeBanner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    button_text = models.CharField(max_length=50, default="Shop Now")
    button_link = models.CharField(max_length=200, default="/products/")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title