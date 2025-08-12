from django.db import models
from students.models import Student
from courses.models import Course
from django.core.exceptions import ValidationError
# Create your models here.

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')  # Prevents duplicate enrollments

    def clean(self):
        # Additional validation to prevent duplicate enrollments
        if Enrollment.objects.filter(student=self.student, course=self.course).exists():
            raise ValidationError('This student is already enrolled in this course.')

    def __str__(self):
        return f"{self.student.name} in {self.course.name}"