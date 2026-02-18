from django.urls import path
from . import views

app_name = 'students' 

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('<int:id>/', views.student_detail, name='student_detail'),
    path('add/', views.student_add, name='student_add'),
    path('<int:id>/edit/', views.student_edit, name='student_edit'),
    path('<int:id>/delete/', views.student_delete, name='student_delete'),
]