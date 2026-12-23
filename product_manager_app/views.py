from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def user_register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "password do not match")

        elif User.objects.filter(username=username).exists():
            messages.error(request, "The user name allreay exists")

        elif User.objects.filter(email=email).exists():
                messages.error(request, "The email allreay exists")
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                
            )
            messages.success(request, "Account create successfull !")
            return redirect('login')



    return render(request, 'register.html')


def user_login(request):

    # login 
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')








def password_reset_request(request):
    return render(request, 'password_reset.html')


def password_reset_confirm(request):
    return render(request, 'password_reset_confirm.html')


def password_reset_done(request):
    return render(request, 'password_reset_done.html')


def password_reset_complate(request):
    return render(request, 'password_reset_complate.html')

@login_required(login_url="/login/")
def user_logout(request):
    logout(request)
    return redirect('login')


@login_required(login_url="/login/")
def home(request):
    return render(request, 'home.html')


@login_required(login_url="/login/")
def expense_list(request):
    return render(request, 'expense_list.html')

@login_required(login_url="/login/")
def expense_create(request):
    return render(request, 'expense_form.html')

@login_required(login_url="/login/")
def expense_update(request):
    return render(request, 'expense_form.html')
@login_required(login_url="/login/")
def expense_delete(request):
    return render(request, 'expense_confirm_delete.html')
    


