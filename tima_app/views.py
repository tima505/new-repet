from django.shortcuts import render, redirect
from .forms import *
from .models import *
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import auth

from django.contrib.auth import authenticate,login,logout
# Create your views here.
def tima(request):
    categorys = Category.objects.all()
    products = tima3.objects.all()
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('tima')
    else:
        form = ProductForm()
    return render(request, 'tima.html', {'categorys': categorys, 'form': form,'products':products})


def tima_products(request,id):
    products = tima3.objects.filter(category_id=id)
    return render(request,'tima_product.html',{'products': products})

def tima_products3(request,id):
    product = tima3.objects.get(id=id)
    return render(request,'tima3.html',{'product': product})    


def registerPage(request):
    form = CreateUserForm()
    if request.method=='POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    context = {'form': form}
    return render(request , 'register.html', context)
   

def login_page(request):
    form = LoginForm(request, data = request.POST)

    if form.is_valid():
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username=username,password=password)

        if user is not None:
            auth.login(request,user)
            return redirect('dashboard')

    

    return render(request, 'login.html', {'form':form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')