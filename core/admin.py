from django.contrib import admin
from .models import Habit, DailyLog

admin.site.register(Habit)
admin.site.register(DailyLog)