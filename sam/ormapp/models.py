from django.db import models

class CourseRegistration(models.Model):
    registration_id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    course_name = models.CharField(max_length=100)
    semester = models.IntegerField()
    registered_on = models.DateField()

    def __str__(self):
        return f"{self.student_name} - {self.course_name}"

# Create your models here.
