from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from classbaseviewapp.forms import ClassForm
# Create your views here.
class SimpleView(View):
    def get(self,request):
        return HttpResponse("hello this is class view")


class TemplateView(View):
        def get(self,request):
            return render(request, 'classbaseviewapp/classbase.html')


class PostForm(View):
     def get(self,request):
          fm=ClassForm()
          return render(request, 'classbaseviewapp/form.html',{'fm':fm})


     def post(self,request):
          fm=ClassForm(request.POST)
          if fm.is_valid():
               nm=fm.cleaned_data['name']
               print("name: ",nm)
               return HttpResponse("done")
     