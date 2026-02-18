from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .models import Profile

# 1. HOME
def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'core/home.html')

# 2. ASOSIY DASHBOARD (DISPETCHER)
@login_required
def dashboard(request):
    """ 
    Foydalanuvchini Profile modelidagi rolini tekshirib, 
    tegishli sahifaga redirect qiladi.
    """
    # Profil mavjudligini tekshiramiz
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        # Agar qandaydir sabab bilan profil ochilmagan bo'lsa (masalan, signaldan oldin ochilgan userlar)
        profile = Profile.objects.create(user=request.user)

    # 1. Admin tekshiruvi (Superuser yoki roli 'admin' bo'lsa)
    if request.user.is_superuser or profile.role == 'admin':
        return admin_dashboard(request)
    
    # 2. O'qituvchi tekshiruvi
    elif profile.role == 'teacher':
        # teachers/urls.py dagi dashboardga yuboramiz
        return redirect('teachers:teacher_dashboard')
    
    # 3. Talaba tekshiruvi
    elif profile.role == 'student':
        # students/urls.py dagi dashboardga yuboramiz (buni hali yasaymiz)
        return redirect('students:student_dashboard')
    
    return render(request, 'core/dashboard.html', {'role': 'Foydalanuvchi'})

# --- ADMIN DASHBOARD ---
@login_required
def admin_dashboard(request):
    from students.models import Student
    from teachers.models import Teacher
    from courses.models import Course
    
    context = {
        'total_students': Student.objects.count(),
        'total_teachers': Teacher.objects.count(),
        'total_courses': Course.objects.count(),
        'role': 'Admin',
        'active_tab': 'dashboard'
    }
    return render(request, 'dashboard/admin.html', context)

# REGISTER (Ixtiyoriy, agar saytda o'zi ro'yxatdan o'tish ochiq bo'lsa)
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Default role 'student' bo'ladi (Profile modelida shunday yozilgan)
            login(request, user)
            messages.success(request, f'Xush kelibsiz, {user.username}!')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'core/register.html', {'form': form})