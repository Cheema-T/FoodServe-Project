from django import forms
from .models import FoodItem, FoodCategory

class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = ['name', 'category', 'description', 'price', 'image', 
                  'is_available', 'spice_level', 'dietary_info', 'preparation_time']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class FoodCategoryForm(forms.ModelForm):
    class Meta:
        model = FoodCategory
        fields = ['name', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }