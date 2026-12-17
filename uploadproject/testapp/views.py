from django.shortcuts import render
from testapp.forms import ImageForm
from testapp.models import Image
# Create your views here.
def imageupload(request):
    if request.method=="POST":
        frm=ImageForm(request.POST, request.FILES)
        if frm.is_valid():
            frm.save()
            
            return render(request, 'testapp/uploadimage.html',{'frm':frm})
    frm=ImageForm()
    img=Image.objects.all()
    return render(request, 'testapp/uploadimage.html',{'img':img,'frm':frm})

    