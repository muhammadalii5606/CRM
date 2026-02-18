from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from core.views import home, dashboard, register 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Asosiy sahifalar (Core app)
    path('', home, name='home'),
    path('dashboard/', dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('register/', register, name='register'),
    
    # Ilovalarning URL manzillari
    # Har bir ilovaga namespace berish {% url 'teachers:list' %} kabi chaqirish imkonini beradi
    path('students/', include('students.urls', namespace='students')), 
    path('teachers/', include('teachers.urls', namespace='teachers')), 
    path('courses/', include('courses.urls', namespace='courses')),
    path('finance/', include('finance.urls', namespace='finance')),
]

# Media va Static fayllarni rasm/video yuklanganda brauzerda ko'rish uchun
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)