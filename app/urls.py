from django.urls import path
from .views import *


urlpatterns = [
    path('register',regpage,name='register1'),
    path('login',inpage,name='login1'),
    path('expens',propage,name='expenses1'),
    path('logout',outpage,name='logout1'),
    path('addexp',addexp,name='addexp1'),
    path('profileedit',profileedit,name='profileedit1')
]