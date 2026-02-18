from django import forms
from django.contrib.auth.models import User
from .models import Student

class StudentAddForm(forms.ModelForm):
    first_name = forms.CharField(max_length=100, label="Ismi")
    last_name = forms.CharField(max_length=100, label="Familiyasi")
    username = forms.CharField(max_length=100, label="Username")
    email = forms.EmailField(label="Email")

    class Meta:
        model = Student
        fields = ['student_id', 'parent_name', 'parent_phone', 'birth_date', 'status']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['parent_name'].required = False
        self.fields['parent_phone'].required = False
        self.fields['status'].required = False