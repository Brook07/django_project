from django.shortcuts import render
from .models import HomeBanner

def home(request):
    banner = HomeBanner.objects.filter(is_active=True).first()

    context = {
        "banner": banner,
    }
    return render(request, "home/home.html", context)
