# from django.shortcuts import render, get_object_or_404, redirect
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from .models import Course, Enrollment
# from teachers.models import Teacher
# from students.models import Student

# @login_required
# def course_list(request):
#     courses = Course.objects.filter(is_active=True)
#     return render(request, 'courses/list.html', {
#         'courses': courses,
#         'total_courses': courses.count()
#     })

# @login_required
# def course_detail(request, id):
#     course = get_object_or_404(Course, id=id)
#     enrollments = Enrollment.objects.filter(course=course).select_related('student__user')
#     return render(request, 'courses/detail.html', {
#         'course': course,
#         'enrollments': enrollments,
#         'total_students': enrollments.count()
#     })

# @login_required
# def course_add(request):
#     if request.method == 'POST':
#         name = request.POST.get('name')
#         code = request.POST.get('code')
#         description = request.POST.get('description', '')
#         price = request.POST.get('price', 0)
#         level = request.POST.get('level', 'intermediate')
#         duration_hours = request.POST.get('duration_hours')
#         teacher_id = request.POST.get('teacher')
#         student_ids = request.POST.getlist('students') # Bir nechta talabani olish

#         if name and code and duration_hours:
#             try:
#                 # 1. Kursni yaratish
#                 new_course = Course.objects.create(
#                     name=name,
#                     code=code,
#                     description=description,
#                     price=price if price else 0,
#                     level=level,
#                     duration_hours=duration_hours,
#                     teacher_id=teacher_id if teacher_id else None,
#                     is_active=True
#                 )

#                 # 2. Talabalarni biriktirish (agar tanlangan bo'lsa)
#                 if student_ids:
#                     for s_id in student_ids:
#                         student = Student.objects.get(id=s_id)
#                         Enrollment.objects.get_or_create(student=student, course=new_course)

#                 messages.success(request, f'"{name}" kursi muvaffaqiyatli yaratildi!')
#                 return redirect('courses:course_detail', id=new_course.id)
#             except Exception as e:
#                 messages.error(request, f"Xatolik yuz berdi: {e}")
#         else:
#             messages.error(request, "Iltimos, barcha majburiy (*) maydonlarni to'ldiring!")
    
#     teachers = Teacher.objects.all()
#     students = Student.objects.all()
#     return render(request, 'courses/add.html', {
#         'teachers': teachers,
#         'students': students
#     })

# @login_required
# def course_edit(request, id):
#     course = get_object_or_404(Course, id=id)
#     if request.method == 'POST':
#         course.name = request.POST.get('name', course.name)
#         course.code = request.POST.get('code', course.code)
#         course.description = request.POST.get('description', course.description)
#         course.price = request.POST.get('price', course.price) or 0
        
#         teacher_id = request.POST.get('teacher')
#         course.teacher_id = teacher_id if teacher_id else None
#         course.save()
        
#         messages.success(request, f'"{course.name}" kursi yangilandi!')
#         return redirect('courses:course_detail', id=course.id)
    
#     teachers = Teacher.objects.all()
#     return render(request, 'courses/edit.html', {'course': course, 'teachers': teachers})

# @login_required
# def course_delete(request, id):
#     course = get_object_or_404(Course, id=id)
#     if request.method == 'POST':
#         course_name = course.name
#         course.delete()
#         messages.success(request, f'"{course_name}" kursi o\'chirildi!')
#         return redirect('courses:course_list')
#     return render(request, 'courses/delete.html', {'course': course})

# @login_required
# def enroll_student(request, course_id):
#     course = get_object_or_404(Course, id=course_id)
#     if request.method == 'POST':
#         student_id = request.POST.get('student_id')
#         if student_id:
#             student = get_object_or_404(Student, id=student_id)
#             Enrollment.objects.get_or_create(student=student, course=course)
#             messages.success(request, f'Talaba kursga qo\'shildi!')
#             return redirect('courses:course_detail', id=course.id)
    
#     # BU YERNI O'ZGARTIRDIK: enrollment -> enrollments
#     students = Student.objects.exclude(enrollments__course=course)
#     return render(request, 'courses/enroll.html', {'course': course, 'students': students})


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Enrollment
from teachers.models import Teacher
from students.models import Student

@login_required
def course_list(request):
    courses = Course.objects.filter(is_active=True)
    return render(request, 'courses/list.html', {
        'courses': courses,
        'total_courses': courses.count()
    })

@login_required
def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    enrollments = Enrollment.objects.filter(course=course).select_related('student__user')
    return render(request, 'courses/detail.html', {
        'course': course,
        'enrollments': enrollments,
        'total_students': enrollments.count()
    })

@login_required
def course_add(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        code = request.POST.get('code')
        description = request.POST.get('description', '')
        price = request.POST.get('price', 0)
        level = request.POST.get('level', 'intermediate')
        duration_hours = request.POST.get('duration_hours')
        teacher_id = request.POST.get('teacher')
        student_ids = request.POST.getlist('students')

        if name and code and duration_hours:
            try:
                new_course = Course.objects.create(
                    name=name,
                    code=code,
                    description=description,
                    price=price if price else 0,
                    level=level,
                    duration_hours=duration_hours,
                    teacher_id=teacher_id if teacher_id else None,
                    is_active=True
                )

                if student_ids:
                    for s_id in student_ids:
                        student = Student.objects.get(id=s_id)
                        Enrollment.objects.get_or_create(student=student, course=new_course)

                messages.success(request, f'"{name}" kursi muvaffaqiyatli yaratildi!')
                return redirect('courses:course_detail', id=new_course.id)
            except Exception as e:
                messages.error(request, f"Xatolik yuz berdi: {e}")
        else:
            messages.error(request, "Iltimos, barcha majburiy (*) maydonlarni to'ldiring!")
    
    teachers = Teacher.objects.all()
    students = Student.objects.all()
    return render(request, 'courses/add.html', {
        'teachers': teachers,
        'students': students
    })

@login_required
def course_edit(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == 'POST':
        course.name = request.POST.get('name', course.name)
        course.code = request.POST.get('code', course.code)
        course.description = request.POST.get('description', course.description)
        course.price = request.POST.get('price', course.price) or 0
        
        teacher_id = request.POST.get('teacher')
        course.teacher_id = teacher_id if teacher_id else None
        course.save()
        
        messages.success(request, f'"{course.name}" kursi yangilandi!')
        return redirect('courses:course_detail', id=course.id)
    
    teachers = Teacher.objects.all()
    return render(request, 'courses/edit.html', {'course': course, 'teachers': teachers})

@login_required
def course_delete(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == 'POST':
        course_name = course.name
        course.delete()
        messages.success(request, f'"{course_name}" kursi o\'chirildi!')
    return redirect('courses:course_list')

@login_required
def enroll_student(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        if student_id:
            student = get_object_or_404(Student, id=student_id)
            Enrollment.objects.get_or_create(student=student, course=course)
            messages.success(request, f'Talaba kursga qo\'shildi!')
            return redirect('courses:course_detail', id=course.id)
    
    students = Student.objects.exclude(enrollments__course=course)
    return render(request, 'courses/enroll.html', {'course': course, 'students': students})

# YANGI QO'SHILDI: Talabani kursdan olib tashlash
@login_required
def unenroll_student(request, course_id, student_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        enrollment = get_object_or_404(Enrollment, course=course, student_id=student_id)
        enrollment.delete()
        messages.success(request, "Talaba kursdan olib tashlandi.")
    return redirect('courses:course_detail', id=course.id)