from django.db import models

class StudentModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    age=models.IntegerField(null=True)
    subject=models.CharField(max_length=100, null=True)
    contact=models.CharField(max_length=20, null=True)
    city=models.CharField(max_length=100, null=True)

class TeacherModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    contact=models.CharField(max_length=100, null=True)
    department=models.CharField(max_length=100, null=True)
    university=models.CharField(max_length=100, null=True)
    city=models.CharField(max_length=100, null=True)