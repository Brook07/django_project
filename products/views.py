from django.shortcuts import render
from .models import Product

def products(request):
    products = list(Product.objects.all().order_by("id"))
    fallback_images = [
        "products/images/images/pen.jpg",
        "products/images/images/pencil.jpg",
        "products/images/images/eraser.jpg",
    ]

    for index, product in enumerate(products):
        product.display_image = product.image
        if not product.display_image or product.display_image == "products/images/placeholder.jpg":
            if index < len(fallback_images):
                product.display_image = fallback_images[index]
    return render(request, "products/products.html", {"products": products})
