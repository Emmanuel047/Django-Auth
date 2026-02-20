from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth.models import User
from .models import *
from django.contrib.auth.decorators import login_required
# Create your views here.


@login_required
def home(request):
    return render(request, 'home.html')

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username, password = password)

        if user is None:
            messages.error(request, "Invalid Credentials")
            return render(request, 'login.html')
        login(request, user)

        return redirect('home')
    
    return render(request, 'login.html')

def signup_page(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username = username).exists():
            messages.error(request, "Username already taken!")
            return render(request, 'signup.html')
        
        user = User.objects.create_user(
            username = username,
            password = password,
            first_name = first_name,
            last_name = last_name
        )

        user = authenticate(request, username = username, password = password)
        login(request, user)
        messages.success(request, "Account successfully created and logged in succesfully!")

        return redirect('home')
    
    return render(request, 'signup.html')


def logout_view(request):
    logout(request)
    messages.success(request, "You've been logged out!")

    return redirect('login')