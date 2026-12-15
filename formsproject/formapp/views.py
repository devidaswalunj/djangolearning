from django.shortcuts import render
from django.http import HttpResponse
from Template import form
from formapp.froms import Employeeresistration
# Create your views here.
def resistration(request):
    if request.method=="POST":
        emp=Employeeresistration(request.POST)
        if emp.is_valid():
            eno=emp.cleaned_data["eno"]
            ename=emp.clean_data['enme']
            email=emp.cleaned_data['email']
            print("eno")
            print("ename")
            print("email")
            
    else:
        emp=Employeeresistration()
        return render(request, 'form/resistrationforms.html',{'emp':emp})