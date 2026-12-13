
from django.db import models

class CourseRegistration(models.Model):
    student_name = models.CharField(max_length=100)
    register_number = models.CharField(max_length=20)
    course_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    semester = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.student_name
