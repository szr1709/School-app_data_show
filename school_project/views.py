from django.shortcuts import render
from school_app.models import TeacherModel, StudentModel , DepartmentModel , ExamModel , ClassroomModel , CourseModel , AttendanceModel

def home_page(request):
    return render(request , 'home.html')

def teacher_page(request):
    teacher_data = TeacherModel.objects.all()
    context = {
        'teacher_data' : teacher_data
    }
    return render(request , 'teacher.html' , context= context)

def exam_page(request):
    exam_data = ExamModel.objects.all()
    context = {
        'exam_data': exam_data
    }
    return render(request , 'exam.html', context= context)

def department_page(request):
    department_data = DepartmentModel.objects.all()
    context = {
        'department_data': department_data
    }

    return render(request , 'department.html', context= context)

def course_page(request):
    course_data = CourseModel.objects.all()
    context ={
        'course_data' : course_data
    }
    return render(request , 'course.html', context= context)

def class_room_page(request):
    class_data = ClassroomModel.objects.all()
    context ={
            'class_data' : class_data
        }
    
    return render(request , 'class_room.html', context= context)

def attendance_page(request):
    attendance_data = AttendanceModel.objects.all()
    context = {
        'attendance_data' : attendance_data
    }
    return render(request , 'attendance.html', context= context)

def student_page(request):
    student_data = StudentModel.objects.all()
    context = {
        'student_data' : student_data
    }
    return render(request , 'student.html', context=context)