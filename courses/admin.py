from django.contrib import admin
from .models import Course, Enrollment

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'teacher', 'price', 'level', 'is_active')
    list_filter = ('level', 'is_active')
    search_fields = ('code', 'name', 'description')
    list_editable = ('is_active',)

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrollment_date', 'progress', 'grade', 'rating')
    list_filter = ('enrollment_date', 'course')
    search_fields = ('student__user__username', 'course__name')