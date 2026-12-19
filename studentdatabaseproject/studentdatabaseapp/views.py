from django.shortcuts import redirect, render
from studentdatabaseapp.models import Student
# Create your views here.


def insertstudent(request):
    if request.method=="POST":
        student_id = request.POST.get('student_id')         
        fname = request.POST.get('fname')
        mname = request.POST.get('mname')
        lname = request.POST.get('lname')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')         
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        yoa = request.POST.get('yoa')      
        fee = request.POST.get('fee')
        course_name = request.POST.get('course_name')
        photo = request.FILES.get('photo')
        stu=Student(student_id=student_id,first_name=fname,middle_name=mname,last_name=lname,gender=gender,date_of_birth=dob,email=email,
                    phone_number=phone,years_of_admission=yoa,fee=fee,course_name=course_name,photo=photo)
        stu.save()
        return render(request,'studentdatabaseapp/insertstudentrecord.html')

    else:
        return render(request,'studentdatabaseapp/insertstudentrecord.html')


def  studentrecord(request):
    stu=Student.objects.all()
    return render(request,'studentdatabaseapp/studentrecord.html',{'stu':stu})


def updatestudent(request, id):
    stu = Student.objects.get(student_id=id)
    if request.method == "POST":
        stu.first_name = request.POST.get('fname')
        stu.middle_name = request.POST.get('mname')
        stu.last_name = request.POST.get('lname')
        stu.gender = request.POST.get('gender')
        stu.date_of_birth = request.POST.get('dob') or None
        stu.email = request.POST.get('email')
        stu.phone_number = request.POST.get('phone')
        stu.years_of_admission = request.POST.get('yoa') or 0
        stu.fee = request.POST.get('fee') or None
        stu.course_name = request.POST.get('course_name')
        photo = request.FILES.get('photo')
        if photo:
            stu.photo = photo
        stu.save()
        return redirect('studentrecord')

    return render(request, 'studentdatabaseapp/studentupdate.html', {'stu': stu})


def deletestudent(request, id):
    stu = Student.objects.get(student_id=id)
    if request.method == "POST":
        stu.delete()
        return redirect('studentrecord')
    return render(request, 'studentdatabaseapp/studentdelete.html', {'stu': stu})