from django.db import models
from teachers.models import Teacher

# Create your models here.
class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    teacher = models.ForeignKey(
        Teacher, on_delete=models.CASCADE, 
        related_name='courses',
        null=True, blank=True
    )

    # def __str__(self):
    #     return self.name
    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} (Taught by: {self.teacher.name if self.teacher else 'No teacher'})"
