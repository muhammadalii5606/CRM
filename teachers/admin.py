from django.contrib import admin
from .models import Teacher, Attendance

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('teacher_id', 'user', 'specialization', 'status')
    search_fields = ('teacher_id', 'user__first_name', 'user__last_name')

admin.site.register(Attendance)