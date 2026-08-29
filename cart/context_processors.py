from django.db.models import Sum

from .models import CartItem


def cart_count(request):
    session_key = request.session.session_key
    if not session_key:
        return {"cart_count": 0}

    count = CartItem.objects.filter(session_key=session_key).aggregate(
        total_quantity=Sum("quantity")
    )["total_quantity"] or 0
    return {"cart_count": count}
