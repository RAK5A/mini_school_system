from django.shortcuts import render, redirect, get_object_or_404
from enrollments.decorators import login_required
from .models import Enrollment
from students.models import Student
from courses.models import Course
from .forms import EnrollmentForm

@login_required
def enrollment_list(request):
    enrollments = Enrollment.objects.all().select_related('student', 'course')
    return render(request, "enrollment/enrollment_list.html", {'enrollments':enrollments})

@login_required
def enrollment_add(request):
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('enrollment_list')
    else:
        form = EnrollmentForm()
    return render(request, 'enrollment/enrollment_add.html', {'form': form})

@login_required
def enrollment_detail(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)
    return render(request, 'enrollment/enrollment_detail.html', {'enrollment': enrollment})

@login_required
def enrollment_delete(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)
    if request.method == 'POST':
        enrollment.delete()
        return redirect('enrollment_list')
    return render(request, 'enrollment/enrollment_delete.html', {'enrollment': enrollment})
