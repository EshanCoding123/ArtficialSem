
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect,render
from django.contrib.auth import login

def signup(request):
    if request.method=="POST":
        form=UserCreationForm()
    else:
        
    return render(request,"")