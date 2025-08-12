from django.shortcuts import render, HttpResponse, redirect
from .models import Student
from .forms import StudentAddForm, StudentEditForm
from enrollments.decorators import login_required


@login_required
def student_list(request):
    students=Student.objects.all()
    return render(request, 'student/student_list.html', {'students':students})

@login_required
def student_add(request):
    form = StudentAddForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "student/student_add.html", {"form":form})

@login_required
def student_edit(request, pk):
    student = Student.objects.filter(pk = pk).first()
    # select top 1 *from Customer where id = id (from mySQL sever instead)
    form = StudentEditForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "student/student_edit.html", {"form":form})

@login_required
def student_delete(request, pk):
    student = Student.objects.filter(pk = pk).first()
    if request.method == "POST":
        student.delete()
        return redirect("student_list")
    return render(request, "student/student_delete.html", {"students":student})