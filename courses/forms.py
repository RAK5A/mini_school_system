# from django import forms
# from .models import Course


# class CourseAddForm(forms.ModelForm):
#     class Meta:
#         model = Course
#         fields = '__all__'

# class CourseEditForm(forms.ModelForm):
#     class Meta:
#         model = Course
#         fields = '__all__'

from django import forms
from .models import Course
from teachers.models import Teacher

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name', 'description', 'teacher']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['teacher'].queryset = Teacher.objects.all().order_by('name')
        self.fields['teacher'].label_from_instance = lambda obj: f"{obj.name} ({obj.email})"