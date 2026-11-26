from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import *


    
class RegForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email']

class Proform(forms.ModelForm):
    class Meta:
        model = Pro
        exclude = ['user']



class Expform(forms.ModelForm):
    class Meta:
        model = Expenses
        exclude = ['user']

