# from django.urls import path
# from . import views

# app_name = 'courses'

# urlpatterns = [
#     path('', views.course_list, name='course_list'),
#     path('<int:id>/', views.course_detail, name='course_detail'),
#     path('add/', views.course_add, name='course_add'),
#     path('<int:id>/edit/', views.course_edit, name='course_edit'),
#     path('<int:id>/delete/', views.course_delete, name='course_delete'),
#     path('<int:course_id>/enroll/', views.enroll_student, name='enroll_student'),
# ]



from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('<int:id>/', views.course_detail, name='course_detail'),
    path('add/', views.course_add, name='course_add'),
    path('<int:id>/edit/', views.course_edit, name='course_edit'),
    path('<int:id>/delete/', views.course_delete, name='course_delete'),
    path('<int:course_id>/enroll/', views.enroll_student, name='enroll_student'),
    # Yangi path
    path('<int:course_id>/unenroll/<int:student_id>/', views.unenroll_student, name='unenroll_student'),
]