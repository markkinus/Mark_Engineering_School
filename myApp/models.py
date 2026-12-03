from django.db import models

# Create your models here.

# Model for storing student information
class Students (models.Model):
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(unique=True)
    enrollment_date = models.DateField(auto_now_add=True)

    # String representation of the model
    def __str__(self):
        return self.student_name