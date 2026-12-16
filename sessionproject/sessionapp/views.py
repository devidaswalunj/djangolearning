from django.shortcuts import render

# Create your views here.
def setsession(request):
    return render(request, 'sessionapp/setsession.html')


def getsession(request):
    return render(request, 'sessionapp/getsession.html')

def deletesession(request):
    return render(request, 'sessionapp/deletesession.html')