from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ExpenseForm, ProForm, RegForm
from .models import Expenses, Pro


def regpage(request):
    if request.method == 'POST':
        form = RegForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"user registered successfully ")
            return redirect(inpage)
    else:
        form = RegForm()
    return render(request, 'reg1.html', {'form': form})

def inpage(request):
    if request.method == 'POST':
        username = request.POST.get('n1')
        password = request.POST.get('p1')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect(propage)
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login1.html')


@require_POST
def outpage(request):
    logout(request)
    return redirect(inpage)


@login_required(login_url="login1")
def propage(request):
    pro = get_object_or_404(Pro, user=request.user)
    posts = Expenses.objects.filter(user=request.user)
    total = posts.aggregate(total=Sum("amount"))["total"] or 0
    balance = pro.income - total
    return render(
        request,
        'profile1.html',
        {'pro': pro, 'posts': posts, 'total': total, 'balance': balance},
    )


@login_required(login_url="login1")
def profileedit(request):
    pro = get_object_or_404(Pro, user=request.user)
    if request.method == 'POST':
        form = ProForm(request.POST, request.FILES, instance=pro)
        if form.is_valid():
            form.save()
            return redirect(propage)
    else:
        form = ProForm(instance=pro)
    return render(request, 'profileedit.html', {'form': form})


@login_required(login_url="login1")
def addexp(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect(propage)
    else:
        form = ExpenseForm()
    return render(request, 'addexp.html', {'form': form})