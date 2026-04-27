from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_view, name='menu'),
    path('item/<slug:slug>/', views.food_detail_view, name='food_detail'),
    path('add/', views.add_food_item, name='add_food'),
    path('edit/<slug:slug>/', views.edit_food_item, name='edit_food'),
    path('delete/<slug:slug>/', views.delete_food_item, name='delete_food'),
]