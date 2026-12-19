from django.shortcuts import redirect, render
from django.http import HttpResponse
from Hospitalstaffprojectapp.models import *
# Create your views here.

def index(request):
    return render(request, 'HospitalstaffprojectappTemplates/index.html')

def allstaff(request):
    doc1=Doctor.objects.all()
    return render(request, 'HospitalstaffprojectappTemplates/allstaff.html',{'doc1': doc1})


def insertdoctor(request):
    if request.method == "POST":
        docid = request.POST.get('docid') or None
        fname = request.POST.get('fname')
        mname = request.POST.get('mname') or None
        lname = request.POST.get('lname')
        gender = request.POST.get('gender') or None
        dob = request.POST.get('dob') or None
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        reg_no = request.POST.get('reg_no')
        yoe = request.POST.get('yoe') or 0
        consultation_fee = request.POST.get('consultation_fee') or None
        bio = request.POST.get('bio') or None
        photo = request.FILES.get('photo')

        doc = Doctor(
            doctor_id=docid,
            first_name=fname,
            middle_name=mname,
            last_name=lname,
            gender=gender,
            date_of_birth=dob,
            email=email,
            phone_number=phone,
            registration_number=reg_no,
            years_of_experience=yoe,
            consultation_fee=consultation_fee,
            bio=bio,
            doctor_photo=photo,
        )
        doc.save()
        return redirect('allstaff')

    return render(request, 'HospitalstaffprojectappTemplates/insertdoctor.html')