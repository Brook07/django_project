from django.urls import path

from . import views

urlpatterns = [
    path('send-email/', views.send_test_email, name='send_test_email'),
    path('bulk-email/', views.send_bulk_email, name='bulk_email'),
]