from django.db import models

# Create your models here.
class Student(models.Model):
    Student_Roll_NO=models.IntegerField()   
    Student_Name=models.CharField(max_length=50)
    Student_Mark=models.IntegerField()

    # def __str__(self):
    #     return self.Student_Name