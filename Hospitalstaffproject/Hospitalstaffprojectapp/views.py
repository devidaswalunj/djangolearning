from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    return render(request, 'HospitalstaffprojectappTemplates/index.html')

def allstaff(request):
    return render(request, 'HospitalstaffprojectappTemplates/allstaff.html')