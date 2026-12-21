from django.shortcuts import redirect, render
from studentdatabaseapp.models import Student
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login as auth_login , logout
from django.contrib.auth.decorators import login_required
# Create your views here.
#registratin views
def register(request):
    if request.method=="POST":
        username=request.POST['username']
        password1=request.POST['password1']
        password2=request.POST['password2']

        if password1 != password2:
            messages.error(request, "password do not match")    
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "user already exists")
            return redirect('register')


        User.objects.create_user(username=username, password=password1)
        messages.success(request, "acount created")
        return redirect('login_user')
    return render(request, 'studentdatabaseapp/register.html')



def user_login(request):
    if request.method=="POST":
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("studentrecord")
        else:
            messages.error(request, "user or password not match")


    return render(request, 'studentdatabaseapp/login.html')

def user_logout(request):
    logout(request)
    return redirect('login_user')



@login_required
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

@login_required
def  studentrecord(request):
    stu=Student.objects.all()
    return render(request,'studentdatabaseapp/studentrecord.html',{'stu':stu})

@login_required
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

@login_required
def deletestudent(request, id):
    stu = Student.objects.get(student_id=id)
    if request.method == "POST":
        stu.delete()
        return redirect('studentrecord')
    return render(request, 'studentdatabaseapp/studentdelete.html', {'stu': stu})