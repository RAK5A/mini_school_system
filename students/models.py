from django.db import models

class Student(models.Model):
    class Gender(models.TextChoices):
        MALE = 'M', 'Male'
        FEMALE = 'F', 'Female'
        OTHER = 'O', 'Other'
    
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    # Add the new gender field
    gender = models.CharField(
        max_length=1,
        choices=Gender.choices,
        default=Gender.OTHER  
    )

    def __str__(self):
        return self.name