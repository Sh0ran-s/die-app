from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'meals', api_views.MealViewSet, basename='meal-api')
router.register(r'food-items', api_views.FoodItemViewSet, basename='fooditem-api')

urlpatterns = [
    path('', include(router.urls)),
    path('profile/', api_views.api_profile, name='api-profile'),
    path('info/', api_views.api_app_info, name='api-app-info'),
]
