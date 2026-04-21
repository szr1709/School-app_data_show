from django.db import models

# Create your models here.
class TeacherModel(models.Model):
    name = models.CharField(max_length=100)
    adress = models.CharField(max_length=100)
    email = models.EmailField()

class StudentModel(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    roll_num = models.IntegerField()

    def __str__(self):
        return self.name
    
class DepartmentModel(models.Model):
    name = models.CharField(max_length=100)
    head = models.CharField(max_length=100)
    office_num = models.CharField(max_length=100)

class CourseModel(models.Model):
    title = models.CharField(max_length=100)
    code = models.CharField(max_length=20)
    credit = models.IntegerField()

class ExamModel(models.Model):
    subject = models.CharField(max_length=100)
    date = models.DateField()
    total_marks = models.IntegerField()

class ClassroomModel(models.Model):
    room_num = models.CharField(max_length=10)
    capacity = models.IntegerField()
    building = models.CharField(max_length=100)


class AttendanceModel(models.Model):
    student_name = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=10)
