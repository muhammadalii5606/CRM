from django.urls import path
from . import views

app_name = 'teachers' 

urlpatterns = [
    # Adminlar uchun yo'llar
    path('', views.teacher_list, name='teacher_list'),
    path('add/', views.teacher_add, name='teacher_add'),
    path('<int:id>/', views.teacher_detail, name='teacher_detail'),
    path('<int:id>/edit/', views.teacher_edit, name='teacher_edit'),
    path('<int:id>/delete/', views.teacher_delete, name='teacher_delete'),
    path('<int:id>/groups/', views.teacher_groups, name='teacher_groups'),
    
    # O'qituvchining shaxsiy paneli uchun yo'llar
    path('my-dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('attendance/<int:course_id>/', views.group_attendance, name='group_attendance'),
    
    # YANGI: Uy vazifasi qo'shish yo'li
    path('course/<int:course_id>/add-homework/', views.add_homework, name='add_homework'),
]