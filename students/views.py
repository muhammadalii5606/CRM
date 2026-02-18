from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Student
from .forms import StudentAddForm
from courses.models import Enrollment, Course # Course modeli qo'shildi

@login_required
def student_list(request):
    # Faqat 'active' talabalarni chiqaramiz, o'chirilganlar (inactive) ko'rinmaydi
    students = Student.objects.filter(status='active').prefetch_related('enrollments__course__teacher__user').order_by('student_id')
    
    total_students = Student.objects.count()
    active_students = students.count()
    
    context = {
        'students': students,
        'total_students': total_students,
        'active_students': active_students,
        'active_tab': 'students',
    }
    return render(request, 'students/list.html', context)

@login_required
def student_detail(request, id):
    # Kodingiz o'zgarishsiz qoldi
    student = get_object_or_404(Student, id=id)
    enrollments = Enrollment.objects.filter(student=student)
    
    context = {
        'student': student,
        'enrollments': enrollments,
        'active_tab': 'students',
    }
    return render(request, 'students/detail.html', context)

@login_required
def student_add(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        form = StudentAddForm(request.POST)
        course_id = request.POST.get('course')
        if form.is_valid():
            try:
                user = User.objects.create_user(
                    username=form.cleaned_data['username'],
                    first_name=form.cleaned_data['first_name'],
                    last_name=form.cleaned_data['last_name'],
                    email=form.cleaned_data['email'],
                    password='student123'
                )
                student = form.save(commit=False)
                student.user = user
                student.save()

                if course_id:
                    selected_course = Course.objects.get(id=course_id)
                    Enrollment.objects.create(student=student, course=selected_course)

                messages.success(request, "Talaba saqlandi!")
                return redirect('students:student_list')
            except Exception as e:
                messages.error(request, f"Baza xatosi: {e}")
        else:
            # AGAR FORMA XATO BO'LSA, SHU YERDA XABAR BERADI
            messages.error(request, "Forma ma'lumotlarida xatolik bor. Iltimos, barcha maydonlarni tekshiring!")
    else:
        form = StudentAddForm()
    
    return render(request, 'students/add.html', {'form': form, 'courses': courses})

@login_required
def student_edit(request, id):
    # Kodingiz o'zgarishsiz qoldi
    student = get_object_or_404(Student, id=id)
    
    if request.method == 'POST':
        form = StudentAddForm(request.POST, instance=student)
        if form.is_valid():
            user = student.user
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            user.username = form.cleaned_data['username']
            user.email = form.cleaned_data['email']
            user.save()
            
            form.save()
            
            messages.success(request, 'Talaba ma\'lumotlari muvaffaqiyatli yangilandi!')
            return redirect('students:student_list') # id=student.id o'rniga listga qaytish qulayroq
    else:
        form = StudentAddForm(instance=student, initial={
            'first_name': student.user.first_name,
            'last_name': student.user.last_name,
            'username': student.user.username,
            'email': student.user.email,
        })
    
    context = {
        'student': student,
        'form': form,
        'active_tab': 'students',
    }
    return render(request, 'students/edit.html', context)

@login_required
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        # O'chirish o'rniga statusni o'zgartiramiz (Siz xohlagandek)
        student.status = 'inactive'
        student.save()
        messages.success(request, 'Talaba ro\'yxatdan olib tashlandi!')
    return redirect('students:student_list')