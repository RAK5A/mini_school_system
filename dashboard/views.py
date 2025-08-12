from enrollments.models import Enrollment
from django.shortcuts import render
from students.models import Student
from teachers.models import Teacher
from courses.models import Course
from enrollments.decorators import login_required

# Create your views here.
@login_required
def dashboard(request):
    context = {
        'student_count': Student.objects.count(),
        'teacher_count': Teacher.objects.count(),
        'course_count': Course.objects.count(),
        'enrollment_count': Enrollment.objects.count(),
    }
    return render(request, 'dashboard/home.html', context)