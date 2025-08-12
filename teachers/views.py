from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from .models import Teacher
from .forms import TeacherAddForm, TeacherEditForm
from enrollments.decorators import login_required

# def teacher_list(request, pk):
#     teacher = get_object_or_404(Teacher, pk=pk)
#     courses = teacher.courses.all()  # Using the related_name
#     return render(request, 'teacher/teacher_list.html', {
#         'teacher': teacher,
#         'courses': courses
#     })
@login_required
def teacher_list(request):
    teachers=Teacher.objects.all()
    return render(request, 'teacher/teacher_list.html', {'teachers':teachers})

@login_required
def teacher_add(request):
    form = TeacherAddForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "teacher/teacher_add.html", {"form":form})

@login_required
def teacher_edit(request, pk):
    teacher = Teacher.objects.filter(pk = pk).first()
    # select top 1 *from Customer where id = id (from mySQL sever instead)
    form = TeacherEditForm(request.POST or None, instance=teacher)
    if form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "teacher/teacher_edit.html", {"form":form})

@login_required
def teacher_delete(request, pk):
    teacher = Teacher.objects.filter(pk = pk).first()
    if request.method == "POST":
        teacher.delete()
        return redirect("teacher_list")
    return render(request, "teacher/teacher_delete.html", {"teachers":teacher})