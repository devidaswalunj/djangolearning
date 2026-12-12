from django.shortcuts import render
from django.http import HttpResponse
from testapp import models
# Create your views here.
def studentinfo(request):
    student=models.Student.objects.all()
    return render(request,'testapp/student.html',{'student':student})