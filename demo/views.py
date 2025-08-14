# from email import message
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from .models import *
from.import forms
from.forms import *
# Create your views here.
def sample(request):
    return render(request,'new.html')

def index(request):
    return render(request,'index.html')

def books(request):
    return render(request,'books.html')

def studentdetails(request):
    studetails = StudentInfo.objects.all()
    return render(request, 'studentdetails.html' ,context={'studetails':studetails})

def userRegister(request):
    if request.method == 'POST':
        reg = RegisterModel()
        reg.Name = request.POST.get("Name")
        reg.Mobile = request.POST.get("Mobile")
        reg.Adress = request.POST.get("Adress")
        reg.Email = request.POST.get("Email")
        reg.password = request.POST.get("password")
        reg.save()
    form = forms.RegisterForm()
    return render(request,'register.html',context={'form':form})


def CustomerDetails(request):
    form = CustomerDataForm()
    if request.method == "POST":
        form = CustomerDataForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Data Saved Successfully")
    return render(request,'customerdetails.html',context={'form':form})

def Customerdata(request):
    cst=Customer.objects.all()
    return render(request,'customer.html',context={'cst':cst})


def deletecust(request,id):
    cust=Customer.objects.get(id=id)
    cust.delete()
    return redirect('/customer')


def updatecust(request,id):
    cust=Customer.objects.get(id=id)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=cust)
        if form.is_valid():
            form.save()
            return redirect('/customer')
    return render(request, 'updatecust.html',context={"cust":cust})


def addcust(request):
    form = CustomerForm()
    if request.method == "POST":
        form =CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/customer')
    return render(request,'addcust.html',context={"form":form})



def bookdata(request):
    books = Book.objects.all()
    return render(request,'booksdata.html', context={'books':books})


def showdata(request):
    return render(request,'alertapp.html')

def success(request):
    messages.success(request,'this is success message')
    return render(request,'alertapp.html')