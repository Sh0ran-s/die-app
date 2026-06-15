from rest_framework import serializers
from .models import UserProfile, Meal, FoodItem


class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = ['id', 'name', 'calories', 'protein_g', 'carbs_g', 'fat_g', 'quantity']


class MealSerializer(serializers.ModelSerializer):
    items = FoodItemSerializer(many=True, read_only=True)
    total_calories = serializers.SerializerMethodField()

    class Meta:
        model = Meal
        fields = ['id', 'meal_type', 'date', 'created_at', 'items', 'total_calories']

    def get_total_calories(self, obj):
        return obj.total_calories()


class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'age', 'weight_kg', 'height_cm', 'daily_calorie_goal']
