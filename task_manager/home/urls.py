from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.show_home, name='show_home'),
]