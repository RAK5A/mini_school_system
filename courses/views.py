from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from enrollments.decorators import login_required
from .models import Course
from .forms import CourseForm

@login_required
def course_list(request):
    courses = Course.objects.all().select_related('teacher')
    context = {
        'courses': courses,
        'total_courses': courses.count()
    }
    return render(request, "course/course_list.html", context)

@login_required
def course_add(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Course "{course.name}" added successfully!')
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, "course/course_add.html", {'form': form})

@login_required
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            course = form.save()
            messages.success(request, f'Course "{course.name}" updated successfully!')
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)
    return render(request, "course/course_edit.html", {'form': form})

@login_required
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course_name = course.name
        course.delete()
        messages.success(request, f'Course "{course_name}" deleted successfully!')
        return redirect('course_list')
    return render(request, "course/course_delete.html", {'course': course})


# from django.shortcuts import render, redirect
# from .models import Course
# from .forms import CourseAddForm, CourseEditForm

# # Create your views here.
# def course_list(request):
#     courses = Course.objects.all()
#     return render(request, "course/course_list.html", {'courses':courses})


# def course_add(request):
#    course_form = CourseAddForm(request.POST or None)
#    if course_form.is_valid():
#        course_form.save()
#        return redirect("course_list")
#    return render(request, "course/course_add.html", {'form':course_form})


# def course_edit(request, pk):
#     course = Course.objects.filter(pk = pk).first()
#     # select top 1 *from Customer where id = id (from mySQL sever instead)
#     form = CourseEditForm(request.POST or None, instance=course)
#     if form.is_valid():
#         form.save()
#         return redirect("course_list")
#     return render(request, "course/course_edit.html", {"form":form})


# def course_delete(request, pk):
#     course = Course.objects.filter(pk = pk).first()
#     if request.method == "POST":
#         course.delete()
#         return redirect("course_list")
#     return render(request, "course/course_delete.html", {'course':course})