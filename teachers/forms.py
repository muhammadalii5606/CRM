from django import forms
from django.contrib.auth.models import User
from .models import Teacher
from courses.models import Homework # Yangi modelimiz

class TeacherAddForm(forms.ModelForm):
    """Adminlar o'qituvchi qo'shishi uchun forma"""
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    username = forms.CharField(max_length=100)
    email = forms.EmailField()

    class Meta:
        model = Teacher
        fields = ['teacher_id', 'qualification', 'specialization', 'phone', 'experience', 'salary', 'status', 'bio']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({
                'class': 'form-control',
                'style': 'background: #0f172a; border-color: #334155; color: white;'
            })

class HomeworkForm(forms.ModelForm):
    class Meta:
        model = Homework
        fields = ['title', 'description', 'file', 'video_url', 'deadline']
        widgets = {
            'deadline': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({
                'class': 'form-control',
                'style': 'background: #0f172a; border: 1px solid #334155; color: white; padding: 12px; border-radius: 10px;'
            })