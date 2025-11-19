from django.db import models

# Create your models here.

class Student(models.Model):
    student_number = models.PositiveIntegerField()
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=50)
    feild_of_study = models.CharField(max_length=70)
    gpa = models.FloatField()

    def __str__(self):
        return f'Student:{self.first_name} {self.last_name}'
    
