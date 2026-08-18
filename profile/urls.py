from django.urls import path
from . import views

urlpatterns = [
    path("blog_1/", views.home, name="home"),
    path("blog_1/landingpage/", views.landingpage, name="landingpage"),  
]