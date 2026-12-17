from django.shortcuts import render

# Create your views here.
def setsession(request):
    request.session["lname"]="walunj"
    return render(request, 'sessionapp/setsession.html')


def getsession(request):
    lname=request.session('lname')
    return render(request, 'sessionapp/getsession.html',{'lname':lname})

def deletesession(request):
    if 'name' in request.session:
        del request.session['name']
    return render(request, 'sessionapp/deletesession.html')