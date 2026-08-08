from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

class Habit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    target_days = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def current_streak(self):
        logs = self.dailylog_set.filter(completed=True).order_by('-date')
        if not logs.exists():
            return 0

        streak = 0
        today = timezone.now().date()
        completed_dates = [log.date for log in logs]

        if today not in completed_dates and (today - timedelta(days=1)) not in completed_dates:
            return 0

        check_date = today if today in completed_dates else today - timedelta(days=1)
        
        while check_date in completed_dates:
            streak += 1
            check_date -= timedelta(days=1)
            
        return streak

class DailyLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE)
    date = models.DateField()
    completed = models.BooleanField(default=False)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.habit.name} - {self.date}"