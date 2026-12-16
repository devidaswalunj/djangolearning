from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.
def setcookie(request):
    response=render(request, 'cookieapp/setcookie.html')
    response.set_cookie("name",'devidas', expires=datetime.datetime.utcnow()+datetime.timedelta(days=2))
    return response


def getcookie(request):
    name=request.COOKIES.get('name','dev')
    return render(request, 'cookieapp/getcookie.html', {'name': name})

def deletecookie(request):
    response=render(request, 'cookieapp/deletecookie.html')
    response.delete_cookie('name')
    return response