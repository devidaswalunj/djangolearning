from django.shortcuts import render
from django.http import HttpResponse
from Hospitalstaffprojectapp.models import *
# Create your views here.

def index(request):
    return render(request, 'HospitalstaffprojectappTemplates/index.html')

def allstaff(request):
    doc1=Doctor.objects.all()
    return render(request, 'HospitalstaffprojectappTemplates/allstaff.html',{'doc1': doc1})


def insertdoctor(request):
    if request.method=="POST":
        docid=request.POST.get('docid')
        fname=request.POST.get('fname')
        lname=request.POST.get('lname')
        gender=request.POST.get('gender')
        dob=request.POST.get('dob')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        reg_no=request.POST.get('reg_no')
        yoe=request.POST.get('yoe')
        consultation_fee=request.POST.get('consultation_fee')
        bio=request.POST.get('bio')
        photo=request.POST.get('photo')

        doc = Doctor(doctor_id=docid, first_name=fname, middle_name=lname, last_name=lname, gender=gender, date_of_birth=dob,
        email=email, phone_number=phone, registration_number=reg_no, years_of_experience=yoe, consultation_fee=consultation_fee,
        bio=bio, profile_photo_url=photo)
        doc.save()
        return render(request,'HospitalstaffprojectappTemplates/insertdoctor.html')

    else:
        return render(request,'HospitalstaffprojectappTemplates/insertdoctor.html')