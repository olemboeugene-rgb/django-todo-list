from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from .forms import LoginForm, RegisterForm

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username=cd['username'], password=cd['password'])

            if user is not None:
                login(request, user)
                return redirect('view_task')
            else:
                return HttpResponse("Invalid Credentials")
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form':form})

def register_view(request):
    if request.method =="POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = User.objects.create_user(username=username, password=password, email=email)
            return render(request, 'accounts/registration_successful.html', {'user':user})
    else:
        form = RegisterForm()
    return render(request, 'accounts/signup.html', {'form':form})

def registration_successful(request):
    return render(request, 'accounts/registration_successful.html')