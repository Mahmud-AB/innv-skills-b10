import random
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.views import View
from user.models import User
from django.contrib import messages
from django.contrib.auth import login,authenticate

# Create your views here.
def sign_up(request):
    print(request)
    if request.method == "POST":
        data = request.POST
        print(data)
        name = data.get('name',"") # if empty store none
        email = data.get('email',"")
        password = data.get('password')
        confirm_password = data.get('confirm_password')
        print(password)
        print(confirm_password)
        print(password != confirm_password)
        if password != confirm_password:
            messages.success(request,"confirm password is not same as password")
            return render(request,'pages/sign_up.html')
        username = email.split("@")[0]
        if User.objects.get(email=email).exists():
            messages.success(request,"Email Already Exist")
            return render(request,'pages/sign_up.html')
        user = User.objects.create_user(username=username,full_name=name,email=email,password=password)
        # user.set_password(password)
        # user.save()
        # name = request.POST['name'] # if empty thorugh error
        
    print(messages)
    return render(request,'pages/sign_up.html')

def sign_in(request):
    if request.method == "POST":
        email = request.POST.get('email')
        email = email.lower()
        password = request.POST.get("password")
        user_obj = User.objects.filter(email=email)
        if user_obj.exists():
            username=user_obj.first().username
            user = authenticate(username=username,password=password)
            print(user)
            if user is not None:
                login(request,user)
                return redirect("home_page")
    return render(request,'pages/login.html')