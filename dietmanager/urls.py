from django.urls import path
from . import views
from . import agent_views

urlpatterns = [
    path('', views.diet_dashboard, name='diet_dashboard'),
    path('profile/', views.profile_edit, name='diet_profile'),
    path('meal/add/', views.meal_create, name='meal_create'),
    path('meal/<int:pk>/', views.meal_detail, name='meal_detail'),
    path('meal/<int:pk>/delete/', views.meal_delete, name='meal_delete'),
    path('food/<int:pk>/delete/', views.food_item_delete, name='food_item_delete'),
    path('history/', views.diet_history, name='diet_history'),
    path('agent/', agent_views.agent_dashboard, name='agent_dashboard'),
]
