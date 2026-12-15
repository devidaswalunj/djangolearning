from django.shortcuts import render
from Template import emailapp
# Create your views here.
def emailsend(request):
    return render(request, 'emailapp/sendemail.html')