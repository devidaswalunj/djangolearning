from django import forms

class ClassForm(forms.Form):
    name=forms.CharField(max_length=50)