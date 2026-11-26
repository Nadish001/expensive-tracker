from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from .forms import *
from django.contrib.auth.models import User
from django.contrib import messages
from .models import *

def regpage(request):
    if request.method == 'POST':
        form = RegForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"user registered successfully ")
            return redirect(inpage)
    else:
        form = RegForm()
    return render(request,'reg1.html',{'form':form})

def inpage(request):
    if request.method =='POST':
        n1=request.POST.get('n1')
        p1=request.POST.get('p1')
        # print(n1,p1)
        user = authenticate(request,username=n1,password=p1)
        if user:
            login(request,user)
            return redirect(propage)
        else:
            print("invalid creditential")
    return render(request,'login1.html')

def outpage(request):
    logout(request)
    return redirect(inpage)

def propage(request):
    pro = Pro.objects.get(user = request.user)
    posts = Expenses.objects.filter(user = request.user)
    total = 0
    for p in posts:
        total = total + p.amount
    balance = pro.income - total
    return render(request,'profile1.html',{'pro':pro,'posts':posts,'total':total,'balance':balance})


def profileedit(request):
    pro = Pro.objects.get(user=request.user)
    if request.method =='POST':
        form = Proform(request.POST,request.FILES,instance=pro)
        if form.is_valid():
            form.save()
            return redirect(propage)
    else:
        form = Proform(instance=pro)
    return render(request,'profileedit.html',{"form":form})

def addexp(request):
    if request.method == 'POST':
        form = Expform(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = request.user
            data.save()
            return redirect(propage)
    else:
        form = Expform
    return render(request,'addexp.html',{'form':form})