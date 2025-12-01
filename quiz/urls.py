from django.urls import path
from . import views

app_name = 'quiz'

urlpatterns = [
    path('', views.home, name='home'),
    path('quizzes/', views.quiz_list, name='quiz_list'),
    path('quiz/<int:quiz_id>/', views.quiz_detail, name='quiz_detail'),
    path('quiz/<int:quiz_id>/attempt/', views.quiz_attempt, name='quiz_attempt'),
    path('quiz/<int:quiz_id>/submit/', views.quiz_submit, name='quiz_submit'),
    path('result/<int:submission_id>/', views.quiz_result, name='quiz_result'),
    path('history/', views.quiz_history, name='quiz_history'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

]
