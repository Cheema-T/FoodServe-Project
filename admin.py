from django.contrib import admin
from .models import FoodCategory, FoodItem

@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'is_available', 'spice_level']
    list_filter = ['category', 'is_available', 'spice_level', 'dietary_info']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}