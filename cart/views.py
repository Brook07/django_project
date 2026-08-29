from decimal import Decimal

from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from products.models import Product

from .models import CartItem


def cart_page(request):
    session_key = request.session.session_key
    if not session_key:
        request.session.create()
        session_key = request.session.session_key

    cart_items = list(CartItem.objects.filter(session_key=session_key).select_related("product"))
    cart_total = Decimal("0.00")
    for item in cart_items:
        item.line_total = item.product.price * item.quantity
        cart_total += item.line_total
    return render(request, "cart/cart.html", {"cart_items": cart_items, "cart_total": cart_total})


def add_to_cart(request, product_id):
    if request.method != "POST":
        return redirect("products")

    session_key = request.session.session_key
    if not session_key:
        request.session.create()
        session_key = request.session.session_key

    product = get_object_or_404(Product, pk=product_id)
    cart_item, created = CartItem.objects.get_or_create(
        session_key=session_key,
        product=product,
        defaults={"quantity": 1},
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        count = CartItem.objects.filter(session_key=session_key).aggregate(
            total_quantity=Sum("quantity")
        )["total_quantity"] or 0
        return JsonResponse({"success": True, "count": count, "product_name": product.name})

    return redirect(request.META.get("HTTP_REFERER", "products"))
