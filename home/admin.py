from django.contrib import admin
from home.models import Student

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age')
    search_fields = ('name', 'email')
    list_filter = ('city',)
   