from django.shortcuts import render, redirect

from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login as auth_login , logout
from django.contrib.auth.decorators import login_required
# Create your views here.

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
    return render(request, 'loginlogoutapp/register.html')



def user_login(request):
    if request.method=="POST":
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("home")
        else:
            messages.error(request, "user or password not match")


    return render(request, 'loginlogoutapp/login.html')
   
@login_required
def home(request):
    return render(request, 'loginlogoutapp/home.html')
    
def user_logout(request):
    logout(request)
    return redirect('login_user')
    