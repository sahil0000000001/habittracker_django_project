from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Habit, DailyLog

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'core/signup.html', {'form': form})

@login_required(login_url='login')
def dashboard(request):
    user_habits = Habit.objects.filter(user=request.user)
    today = timezone.now().date()
    
    todays_logs = DailyLog.objects.filter(
        habit__user=request.user, 
        date=today, 
        completed=True
    )
    
    logs_by_habit = {log.habit_id: log for log in todays_logs}
    
    for habit in user_habits:
        habit.today_log = logs_by_habit.get(habit.id)
    
    context = {
        'habits': user_habits,
        'username': request.user.username,
    }
    return render(request, 'core/dashboard.html', context)

@login_required(login_url='login')
def add_habit(request):
    if request.method == "POST":
        habit_name = request.POST.get('name')
        habit_target = request.POST.get('target_days')
        Habit.objects.create(
            user=request.user,
            name=habit_name,
            target_days=habit_target
        )
    return redirect('dashboard')

@login_required(login_url='login')
def check_in_habit(request, habit_id):
    if request.method == "POST":
        habit = get_object_or_404(Habit, id=habit_id, user=request.user)
        user_notes = request.POST.get('notes', '')
        today = timezone.now().date()
        
        DailyLog.objects.update_or_create(
            habit=habit,
            date=today,
            defaults={
                'completed': True,
                'notes': user_notes
            }
        )
    return redirect('dashboard')

@login_required(login_url='login')
def habit_detail(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    history = DailyLog.objects.filter(habit=habit, completed=True).order_by('-date')
    context = {
        'habit': habit,
        'history': history,
    }
    return render(request, 'core/habit_detail.html', context)

@login_required(login_url='login')
def delete_habit(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    if request.method == "POST":
        habit.delete()
        return redirect('dashboard')
    return redirect('habit_detail', habit_id=habit.id)

@login_required(login_url='login')
def edit_habit(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id, user=request.user)
    if request.method == "POST":
        habit.name = request.POST.get('name')
        habit.target_days = request.POST.get('target_days')
        habit.save()
        return redirect('habit_detail', habit_id=habit.id)
    return redirect('habit_detail', habit_id=habit.id)