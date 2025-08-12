from django import forms
from .models import Teacher

class TeacherAddForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'

class TeacherEditForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'