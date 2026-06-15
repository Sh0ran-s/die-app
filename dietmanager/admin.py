from django.contrib import admin
from .models import UserProfile, Meal, FoodItem


class FoodItemInline(admin.TabularInline):
    model = FoodItem
    extra = 1


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'weight_kg', 'height_cm', 'daily_calorie_goal')


@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ('user', 'meal_type', 'date')
    list_filter = ('meal_type', 'date')
    inlines = [FoodItemInline]
