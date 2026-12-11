from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def firstview(request):
    return HttpResponse("this this is first project firstview")

def secondview(request):
    return HttpResponse("this this is first project secondview")