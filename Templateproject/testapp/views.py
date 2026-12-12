from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
# Create your views here.
def courses(request):
    return render(request,"testapp/result.html" )
def oops(request):
    return render(request,"testapp/oops.html" )


def Student_details(request):
    dt=datetime.now()
    fname="devidas"
    city="pune"
    d1={'date': dt,  'fname' :fname, 'city' :city}

    return render(request,"testapp/studentdetails.html",d1)

def contactpage(request):
    return render(request, "testapp/contactpage.html")