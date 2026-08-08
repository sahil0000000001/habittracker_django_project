from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from core import views  

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Auth URLs
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    # App URLs
    path('', views.dashboard, name='dashboard'),
    path('check-in/<int:habit_id>/', views.check_in_habit, name='check_in'),
    path('add-habit/', views.add_habit, name='add_habit'),
    path('habit/<int:habit_id>/', views.habit_detail, name='habit_detail'),
    path('habit/<int:habit_id>/delete/', views.delete_habit, name='delete_habit'),
    path('habit/<int:habit_id>/edit/', views.edit_habit, name='edit_habit'),
]