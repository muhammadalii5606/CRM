from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True)
    parent_name = models.CharField(max_length=100, blank=True, null=True) # blank va null qo'shildi
    parent_phone = models.CharField(max_length=20, blank=True, null=True) # blank va null qo'shildi
    birth_date = models.DateField(null=True, blank=True)
    enrollment_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, default='active', blank=True, null=True) # blank va null qo'shildi
    
    class Meta:
        ordering = ['student_id']
    
    def __str__(self):
        return f"{self.student_id} - {self.user.get_full_name()}"