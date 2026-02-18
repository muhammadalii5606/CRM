from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone  # To'g'ri import joyi

class Teacher(models.Model):
    STATUS_CHOICES = [
        ('active', 'Faol'),
        ('inactive', 'Faol emas'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    teacher_id = models.CharField(max_length=20, unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    
    # Mutaxassislik va Tajriba
    qualification = models.CharField(max_length=200, help_text="Masalar: Oliy ma'lumotli, PhD")
    specialization = models.CharField(max_length=200, help_text="Masalan: Matematika, Python")
    experience = models.PositiveIntegerField(default=0, help_text="Yillarda")
    
    # Moliya va Holat
    salary = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    
    join_date = models.DateField(auto_now_add=True)
    bio = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-join_date']

    def __str__(self):
        return f"{self.teacher_id} - {self.user.get_full_name()}"
    
class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Keldi'),
        ('absent', 'Kelmadi'),
        ('late', 'Kech qoldi'),
    ]

    # Qaysi guruh (kurs) uchun davomat qilinayapti
    course = models.ForeignKey('courses.Course', on_delete=models.CASCADE, related_name='attendances')
    # Qaysi talaba
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE, related_name='attendances')
    # Davomat sanasi (timezone.now qavssiz yoziladi, aks holda hamma uchun bir xil vaqtni qotirib qo'yadi)
    date = models.DateField(default=timezone.now)
    # Holati
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='present')
    # Izoh
    note = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        # Bir kunda bitta guruhda bitta talabaga faqat bir marta davomat qilish imkoni
        unique_together = ['student', 'course', 'date']
        ordering = ['-date']

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"