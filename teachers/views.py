from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction
from django.utils import timezone

from .models import Teacher, Attendance
from .forms import TeacherAddForm, HomeworkForm  # HomeworkForm qo'shildi
from courses.models import Course, Homework      # Course modellari qo'shildi

# --- ADMINLAR UCHUN O'QITUVCHILARNI BOSHQARISH ---

@login_required
def teacher_list(request):
    teachers = Teacher.objects.all().select_related('user').order_by('teacher_id')
    return render(request, 'teachers/list.html', {
        'teachers': teachers, 
        'total_teachers': teachers.count(),
        'active_tab': 'teachers'
    })

@login_required
def teacher_detail(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    return render(request, 'teachers/detail.html', {'teacher': teacher, 'active_tab': 'teachers'})

@login_required
def teacher_add(request):
    if request.method == 'POST':
        form = TeacherAddForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    user = User.objects.create(
                        username=form.cleaned_data['username'],
                        first_name=form.cleaned_data['first_name'],
                        last_name=form.cleaned_data['last_name'],
                        email=form.cleaned_data['email']
                    )
                    user.set_password('teacher123')
                    user.save()
                    teacher = form.save(commit=False)
                    teacher.user = user
                    teacher.save()
                messages.success(request, f"{user.get_full_name()} muvaffaqiyatli qo'shildi!")
                return redirect('teachers:teacher_list')
            except Exception as e:
                messages.error(request, f"Xatolik: {str(e)}")
    else:
        form = TeacherAddForm()
    return render(request, 'teachers/add.html', {'form': form, 'active_tab': 'teachers'})

@login_required
def teacher_edit(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    if request.method == 'POST':
        form = TeacherAddForm(request.POST, instance=teacher)
        if form.is_valid():
            try:
                with transaction.atomic():
                    u = teacher.user
                    u.first_name, u.last_name = form.cleaned_data['first_name'], form.cleaned_data['last_name']
                    u.username, u.email = form.cleaned_data['username'], form.cleaned_data['email']
                    u.save()
                    form.save()
                    messages.success(request, "Ma'lumotlar yangilandi!")
                    return redirect('teachers:teacher_detail', id=teacher.id)
            except Exception as e:
                messages.error(request, f"Xatolik: {str(e)}")
    else:
        form = TeacherAddForm(instance=teacher, initial={
            'first_name': teacher.user.first_name, 'last_name': teacher.user.last_name,
            'username': teacher.user.username, 'email': teacher.user.email,
        })
    return render(request, 'teachers/edit.html', {'form': form, 'teacher': teacher})

@login_required
def teacher_delete(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    if request.method == 'POST':
        user = teacher.user
        teacher.delete()
        user.delete()
        messages.success(request, "O'qituvchi o'chirildi.")
    return redirect('teachers:teacher_list')

# --- O'QITUVCHI SHAXSIY PANELI (DASHBOARD & HOMEWORK) ---

@login_required
def teacher_dashboard(request):
    teacher = get_object_or_404(Teacher, user=request.user)
    courses = teacher.course_set.all()
    return render(request, 'teachers/dashboard.html', {
        'teacher': teacher, 'courses': courses,
        'total_groups': courses.count(), 'active_tab': 'my_dashboard'
    })

@login_required
def add_homework(request, course_id):
    teacher = get_object_or_404(Teacher, user=request.user)
    course = get_object_or_404(Course, id=course_id, teacher=teacher)
    
    if request.method == 'POST':
        form = HomeworkForm(request.POST, request.FILES)
        if form.is_valid():
            homework = form.save(commit=False)
            homework.course = course
            homework.save()
            messages.success(request, f"{course.name} uchun yangi vazifa yuborildi!")
            return redirect('teachers:teacher_dashboard')
    else:
        form = HomeworkForm()
    
    return render(request, 'teachers/add_homework.html', {
        'form': form, 
        'course': course, 
        'teacher': teacher,
        'active_tab': 'homework' # Sidebar uchun
    })

@login_required
def group_attendance(request, course_id):
    teacher = get_object_or_404(Teacher, user=request.user)
    course = get_object_or_404(Course, id=course_id, teacher=teacher)
    enrollments = course.enrollments.all().select_related('student__user')
    today = timezone.now().date()

    if request.method == 'POST':
        with transaction.atomic():
            for enrollment in enrollments:
                status = request.POST.get(f'status_{enrollment.student.id}')
                note = request.POST.get(f'note_{enrollment.student.id}', '')
                if status:
                    Attendance.objects.update_or_create(
                        student=enrollment.student, course=course, date=today,
                        defaults={'status': status, 'note': note}
                    )
        messages.success(request, "Davomat saqlandi!")
        return redirect('teachers:teacher_dashboard')

    existing_att = Attendance.objects.filter(course=course, date=today).values('student_id', 'status', 'note')
    att_dict = {a['student_id']: {'status': a['status'], 'note': a['note']} for a in existing_att}

    return render(request, 'teachers/attendance.html', {
        'course': course, 
        'enrollments': enrollments, 
        'today': today, 
        'att_dict': att_dict,
        'teacher': teacher,
        'active_tab': 'attendance' # Sidebar uchun
    })

@login_required
def teacher_groups(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    return render(request, 'teachers/groups.html', {
        'teacher': teacher, 'courses': teacher.course_set.all(), 'active_tab': 'teachers'
    })