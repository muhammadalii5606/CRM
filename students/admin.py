from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'user_full_name', 'parent_name', 'parent_phone', 'status')
    list_filter = ('status', 'enrollment_date')
    search_fields = ('student_id', 'user__username', 'user__first_name', 'user__last_name', 'parent_phone')
    
    def user_full_name(self, obj):
        return obj.user.get_full_name()
    user_full_name.short_description = 'Ism Familya'
    