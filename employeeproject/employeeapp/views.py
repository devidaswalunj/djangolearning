from django.shortcuts import render
from django.http import response
from employeeapp import models
# Create your views here.
def employee(request):
    employee=models.Employee.objects.all()
    return render(request, 'employeeapp/showemployee.html',{'employee':employee})