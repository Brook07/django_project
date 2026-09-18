from django.contrib import admin
from django.urls import path
from register import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.AddShowView.as_view(), name="addandshow"),
    path('delete/<int:id>/', views.DeleteDataView.as_view(), name="deletedata"),
    path('<int:id>/', views.UpdateDataView.as_view(), name="udata"),
]
