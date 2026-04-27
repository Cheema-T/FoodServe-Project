from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import FoodItem, FoodCategory
from .forms import FoodItemForm
from accounts.decorators import role_required

def menu_view(request):
    category_slug = request.GET.get('category')
    search_query = request.GET.get('search', '')
    
    food_items = FoodItem.objects.filter(is_available=True)
    categories = FoodCategory.objects.all()
    
    if category_slug:
        food_items = food_items.filter(category__slug=category_slug)
    
    if search_query:
        food_items = food_items.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    context = {
        'food_items': food_items,
        'categories': categories,
        'current_category': category_slug,
        'search_query': search_query,
    }
    return render(request, 'menu/menu.html', context)

def food_detail_view(request, slug):
    food_item = get_object_or_404(FoodItem, slug=slug)
    return render(request, 'menu/food_detail.html', {'food_item': food_item})

@login_required
@role_required(['STAFF', 'ADMIN'])
def add_food_item(request):
    if request.method == 'POST':
        form = FoodItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Food item added successfully!')
            return redirect('menu')
    else:
        form = FoodItemForm()
    return render(request, 'menu/add_food.html', {'form': form})

@login_required
@role_required(['STAFF', 'ADMIN'])
def edit_food_item(request, slug):
    food_item = get_object_or_404(FoodItem, slug=slug)
    if request.method == 'POST':
        form = FoodItemForm(request.POST, request.FILES, instance=food_item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Food item updated successfully!')
            return redirect('food_detail', slug=food_item.slug)
    else:
        form = FoodItemForm(instance=food_item)
    return render(request, 'menu/edit_food.html', {'form': form, 'food_item': food_item})

@login_required
@role_required(['STAFF', 'ADMIN'])
def delete_food_item(request, slug):
    food_item = get_object_or_404(FoodItem, slug=slug)
    if request.method == 'POST':
        food_item.delete()
        messages.success(request, 'Food item deleted successfully!')
        return redirect('menu')
    return render(request, 'menu/delete_food.html', {'food_item': food_item})