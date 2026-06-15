from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import UserProfile, Meal, FoodItem
from .serializers import UserProfileSerializer, MealSerializer, FoodItemSerializer


class MealViewSet(viewsets.ModelViewSet):
    serializer_class = MealSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Meal.objects.filter(user=self.request.user).prefetch_related('items')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FoodItemViewSet(viewsets.ModelViewSet):
    serializer_class = FoodItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FoodItem.objects.filter(meal__user=self.request.user)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    serializer = UserProfileSerializer(profile)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_app_info(request):
    """Returns basic app info — useful for jira-tracker agent to understand this app."""
    return Response({
        'app': 'dietmanager',
        'version': '1.0.0',
        'description': 'Diet Manager — track meals, calories, and nutrition.',
        'endpoints': {
            'dashboard': '/',
            'profile': '/profile/',
            'meals_api': '/api/meals/',
            'food_items_api': '/api/food-items/',
            'profile_api': '/api/profile/',
        },
        'models': ['UserProfile', 'Meal', 'FoodItem'],
        'tech_stack': {
            'framework': 'Django 5.2',
            'frontend': 'Bootstrap 5 + Django Templates',
            'database': 'SQLite',
        },
    })
