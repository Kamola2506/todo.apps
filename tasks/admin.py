from django.contrib import admin
from .models import ToDo
class ToDoAppAdmin(admin.ModelAdmin):
    admin.site.register(ToDo)

