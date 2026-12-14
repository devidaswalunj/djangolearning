from django.shortcuts import render
from django.http import response
from employeeapp import models   #Employee
from django.http import HttpResponse
# Create your views here.
def employee(request):
    employee=models.Employee.objects.all()
    return render(request, 'employeeapp/showemployee.html',{'employee':employee})

def employeedashbord(request):
    return render(request,'employeeapp/employeedashbord.html')

def employeeinsert(request):
    if request.method=="POST":
        #eid=request.POST['eid']    this is one type
        
        eid=request.POST.get('eid')
        eno=request.POST.get('eno')
        ename=request.POST.get('ename')
        esal=request.POST.get('esal')
        emp=models.Employee(id=eid, emp_id=eno,emp_name=ename,emp_salaery=esal)
        emp.save()
        return render(request,'employeeapp/insertemployee.html')
        
    else:
        print("method is post")
        return render(request,'employeeapp/insertemployee.html')

    # emp=models.Employee(15,108,"rohit",5000)
    # emp.save()
    # return  HttpResponse("record save")

def employeeupdate(request,id):
    en=108
    enm="rohit"
    esal=80000
    e1=models.Employee(id=id,emp_id=en,emp_name=enm,emp_salaery=esal)
    e1.save()

    return render(request, 'employeeapp/employeeupdate.html', {'id':id})

def deleteemployee(request,id):
    emp=models.Employee.objects.get(id=id)
    emp.delete()

    return render(request, 'employeeapp/employeedelete.html',{'id':id})