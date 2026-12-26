from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.contrib.sites.shortcuts import get_current_site

from django.template.loader import render_to_string
from django.core.mail import send_mail

from .models import Expense, Categorys
from django.db.models import Sum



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

    if request.method == "POST":
        email = request.POST.get("email")
        user = User.objects.filter(email=email).first()
        if user:
            token = default_token_generator.make_token(user)
            uid= urlsafe_base64_encode(force_bytes(user.pk)) 
            domain = get_current_site(request).domain
            reset_link = f"http://{domain}/password-reset-confirm/{uid}/{token}"

            # send mail 
            subject = "password reset request"
            message = render_to_string("password_reset_email.html",{"reset_link":reset_link})
            send_mail(subject,message, "info@teamrabbil.com", [email])
            return redirect("password_reset_done")
        else:
            message.error(request, "password not found !")
    return render(request, 'password_reset.html')


def password_reset_confirm(request, uidb64,  token):

    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
    except (User.DoesNotExist, ValueError, TypeError):
        messages.error(request, "Invalid reset link")
        return redirect("password-reset")

    if not default_token_generator.check_token(user, token):
        messages.error(request, "Invalid reset link")
        return redirect("password-reset")


    if request.method == "POST":
        new_password = request.POST.get("password1")
        confirm_password = request.POST.get("password2")

        if new_password != confirm_password:
            messages.error(request,"Password do not match ")
        else:
            user.set_password(new_password)
            user.save()
            messages.error(request,"Password reset successfull ")
            return redirect("password_reset_complate")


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
    result = Expense.objects.filter(user = request.user).values('category__name').annotate(total=Sum('amount'))

    
    # return HttpResponse(list(result))
    return render(request, 'home.html',{'result':result})


@login_required(login_url="/login/")
def expense_list(request):

    result = Expense.objects.filter(user=request.user).values().order_by('-date')
    # return HttpResponse(list(result))
    return render(request, 'expense_list.html', {"result":result})


@login_required(login_url="/login/")
def expense_create(request):

    if request.method == "POST":
        category_id = request.POST.get('category')
        amount = request.POST.get('amount')
        description = request.POST.get('description')

        category=Categorys.objects.filter(id=category_id).first() if category_id else None

        if not category:
            messages.error(request, "Category is  required !")
        elif not amount:
            messages.error(request, "Amount is  required !")
        elif not description:
            messages.error(request, "Description is  required !")
        else:
            
            Expense.objects.create(user=request.user, category_id=category_id,amount=amount,description=description)
            messages.success(request, "The create expense successfull !")
            return redirect('expense_list')
    
    categories = Categorys.objects.all()
    return render(request, 'expense_form.html', {'categories': categories})


@login_required(login_url="/login/")
def expense_update(request, expense_id):
    if request.method == "POST":
        category_id = request.POST.get('category')
        amount = request.POST.get('amount')
        description = request.POST.get('description')

        category=Categorys.objects.filter(id=category_id).first() if category_id else None
        expense_id_exist=Expense.objects.filter(id=expense_id).first() if id else None

        if not category:
            messages.error(request, "Category is  required !")
        if not expense_id_exist:
            messages.error(request, "Expense id is  required !")
        elif not amount:
            messages.error(request, "Amount is  required !")
        elif not description:
            messages.error(request, "Description is  required !")
        else:
            expense_data = Expense.objects.get(id=expense_id)
            expense_data.category = category
            expense_data.amount = amount
            expense_data.description = description
            expense_data.save()
           
            messages.success(request, "The Updated expense successfull !")
            return redirect('expense_list')

    categories = Categorys.objects.all()
    expense = Expense.objects.get(user=request.user, id=expense_id)
    return render(request, 'expense_form.html', {'categories': categories,'expense':expense})


@login_required(login_url="/login/")
def expense_delete(request, expense_id):
    if request.method == "POST":
        Expense.objects.filter(user=request.user, id=expense_id).delete()
        messages.success(request, 'The expense delete successfull !')
        return redirect('expense_list')

    result = Expense.objects.get(user = request.user, id = expense_id)
    return render(request, 'expense_confrm_delete.html', {'result':result})
    


