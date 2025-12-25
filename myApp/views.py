from django.shortcuts import render
from myApp.models import *

def studentPage(request):
    if request.method=="POST":
        student_name=request.POST.get('name')
        student_age=request.POST.get('age')
        subject_name=request.POST.get('subject')
        contact_no=request.POST.get('contact')
        city_name=request.POST.get('city')

        student=StudentModel(
            name=student_name,
            age=student_age,
            subject=subject_name,
            contact=contact_no,
            city=city_name,
        )
        student.save()

    studentdata=StudentModel.objects.all()
    context={
        'stdata':studentdata
    }
    return render(request, 'student.html', context)

def teacherPage(request):
    if request.method=="POST":
        teacher_name=request.POST.get('name')
        contact_no=request.POST.get('contact')
        department_name=request.POST.get('department')
        university_name=request.POST.get('university')
        city_name=request.POST.get('city')

        teacher=TeacherModel(
            name=teacher_name,
            contact=contact_no,
            department=department_name,
            university=university_name,
            city=city_name,
        )
        teacher.save()

    teacherdata=TeacherModel.objects.all()
    context={
        'tcdata':teacherdata
    }
    return render(request, 'teacher.html', context)
