from django import forms
from django.forms import ModelForm
from .models import *

class RegisterForm(forms.Form):
    Name = forms.CharField(max_length=10)
    Mobile = forms.IntegerField()
    Adress = forms.CharField(max_length=15)
    Email = forms.EmailField()
    password = forms.CharField(max_length=15)

class CustomerDataForm(ModelForm):
    class Meta:
        model=CustomerDetails
        fields = "__all__"
    

class CustomerForm(ModelForm):
    class Meta:
        model = Customer
        fields = "__all__"


class Bookform(ModelForm):
    class Meta:
        model = Book
        fields = "__all__"