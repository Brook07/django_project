from django.contrib import admin
from django.urls import path
from course import views

urlspatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('learndj/', views.learndj, name='learndj'),
    path('learnpy/', views.learnpy, name='learnpy'),
    path('learnv/', views.learndj3, name='learnv'),
]

# Register your models here.
