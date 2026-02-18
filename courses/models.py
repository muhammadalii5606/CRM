from django.db import models
from teachers.models import Teacher
from students.models import Student

class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner', "Boshlang'ich"),
        ('intermediate', "O'rta"),
        ('advanced', "Ilg'or"),
    ]
    
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    duration_hours = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.code} - {self.name}"
    
    def get_enrollment_count(self):
        return self.enrollments.count()

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateField(auto_now_add=True)
    progress = models.IntegerField(default=0)
    grade = models.CharField(max_length=5, blank=True)
    rating = models.FloatField(default=0.0)
    
    class Meta:
        unique_together = ['student', 'course']
    
    def __str__(self):
        return f"{self.student} - {self.course}"

# --- YANGI MODELLAR ---

class Homework(models.Model):
    """O'qituvchi tomonidan beriladigan vazifa"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='homeworks')
    title = models.CharField(max_length=255)
    description = models.TextField()
    
    # Video yoki rasm uchun maydonlar
    file = models.FileField(upload_to='homeworks/files/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True, help_text="YouTube yoki boshqa video linki")
    
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField()

    def __str__(self):
        return f"{self.title} - {self.course.name}"

class HomeworkSubmission(models.Model):
    """Talaba tomonidan topshiriladigan javob"""
    homework = models.ForeignKey(Homework, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='submissions')
    content = models.TextField(help_text="Vazifa javobi yoki izoh")
    file = models.FileField(upload_to='submissions/', blank=True, null=True)
    
    # O'qituvchi baholashi uchun
    is_checked = models.BooleanField(default=False)
    score = models.IntegerField(default=0)
    teacher_comment = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['homework', 'student']

    def __str__(self):
        return f"{self.student} - {self.homework.title}"