from django import forms
from .models import UserProfile, Meal, FoodItem


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['age', 'weight_kg', 'height_cm', 'daily_calorie_goal']
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'height_cm': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'daily_calorie_goal': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class MealForm(forms.ModelForm):
    class Meta:
        model = Meal
        fields = ['meal_type', 'date']
        widgets = {
            'meal_type': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = ['name', 'calories', 'protein_g', 'carbs_g', 'fat_g', 'quantity']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'calories': forms.NumberInput(attrs={'class': 'form-control'}),
            'protein_g': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'carbs_g': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'fat_g': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'quantity': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 1 cup, 200g'}),
        }
