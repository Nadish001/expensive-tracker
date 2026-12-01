from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Expenses, Pro


class RegForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email"]


class ProForm(forms.ModelForm):
    class Meta:
        model = Pro
        exclude = ["user"]


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expenses
        exclude = ["user"]

