from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Sum
from .models import UserProfile, Meal, FoodItem
from .forms import UserProfileForm, MealForm, FoodItemForm
from datetime import date


@login_required
def diet_dashboard(request):
    today = date.today()
    selected_date = request.GET.get('date', today.isoformat())
    try:
        selected_date = date.fromisoformat(selected_date)
    except ValueError:
        selected_date = today

    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    meals = Meal.objects.filter(user=request.user, date=selected_date).prefetch_related('items')

    total_calories = 0
    total_protein = 0
    total_carbs = 0
    total_fat = 0
    for meal in meals:
        for item in meal.items.all():
            total_calories += item.calories
            total_protein += float(item.protein_g)
            total_carbs += float(item.carbs_g)
            total_fat += float(item.fat_g)

    calorie_remaining = profile.daily_calorie_goal - total_calories
    calorie_pct = min(int((total_calories / profile.daily_calorie_goal) * 100), 100) if profile.daily_calorie_goal > 0 else 0

    context = {
        'profile': profile,
        'meals': meals,
        'selected_date': selected_date,
        'today': today,
        'total_calories': total_calories,
        'total_protein': round(total_protein, 1),
        'total_carbs': round(total_carbs, 1),
        'total_fat': round(total_fat, 1),
        'calorie_remaining': calorie_remaining,
        'calorie_pct': calorie_pct,
    }
    return render(request, 'dietmanager/dashboard.html', context)


@login_required
def profile_edit(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('diet_dashboard')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'dietmanager/profile_form.html', {'form': form})


@login_required
def meal_create(request):
    if request.method == 'POST':
        form = MealForm(request.POST)
        if form.is_valid():
            meal = form.save(commit=False)
            meal.user = request.user
            meal.save()
            messages.success(request, 'Meal added. Now add food items.')
            return redirect('meal_detail', pk=meal.pk)
    else:
        form = MealForm(initial={'date': date.today()})
    return render(request, 'dietmanager/meal_form.html', {'form': form, 'title': 'Add Meal'})


@login_required
def meal_detail(request, pk):
    meal = get_object_or_404(Meal, pk=pk, user=request.user)
    food_form = FoodItemForm()

    if request.method == 'POST':
        food_form = FoodItemForm(request.POST)
        if food_form.is_valid():
            item = food_form.save(commit=False)
            item.meal = meal
            item.save()
            messages.success(request, f'Added {item.name}.')
            return redirect('meal_detail', pk=pk)

    return render(request, 'dietmanager/meal_detail.html', {
        'meal': meal,
        'food_form': food_form,
    })


@login_required
def meal_delete(request, pk):
    meal = get_object_or_404(Meal, pk=pk, user=request.user)
    if request.method == 'POST':
        meal.delete()
        messages.success(request, 'Meal deleted.')
        return redirect('diet_dashboard')
    return render(request, 'dietmanager/meal_confirm_delete.html', {'meal': meal})


@login_required
def food_item_delete(request, pk):
    item = get_object_or_404(FoodItem, pk=pk, meal__user=request.user)
    meal_pk = item.meal.pk
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Food item removed.')
    return redirect('meal_detail', pk=meal_pk)


@login_required
def diet_history(request):
    meals = Meal.objects.filter(user=request.user).prefetch_related('items').order_by('-date')
    from collections import OrderedDict
    dates = OrderedDict()
    for meal in meals:
        if meal.date not in dates:
            dates[meal.date] = {'meals': [], 'total_calories': 0}
        dates[meal.date]['meals'].append(meal)
        dates[meal.date]['total_calories'] += meal.total_calories()

    return render(request, 'dietmanager/history.html', {'dates': dates})
