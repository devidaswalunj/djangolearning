#from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def show(request):
    return HttpResponse("hello django")

def display(request):
    return HttpResponse("<font color='red'> this is django display function<font>")