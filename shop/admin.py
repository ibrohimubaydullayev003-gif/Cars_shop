from django.contrib import admin
from .models import Category, Car

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name') 
    


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'category', 'is_active') 
    list_filter = ('category', 'is_active') 
    search_fields = ('name', 'description') 




