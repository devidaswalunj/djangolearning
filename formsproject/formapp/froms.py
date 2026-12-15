from django import forms

class Employeeresistration(forms.Form):
    eno=forms.IntegerField()
    ename=forms.CharField(max_length=50, required=False)
    email=forms.EmailField()

    
