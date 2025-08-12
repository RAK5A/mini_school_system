from django.contrib import admin
from .models import Enrollment
from students.models import Student
from courses.models import Course
# Register your models here.

# @admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrolled_at')
    list_filter = ('course', 'enrolled_at')
    search_fields = (Student.name, Course.name)