from django.shortcuts import render, redirect

def home(request):
    return render(request, 'home.html')
    
def loginpage(request):
    return render(request, 'loginpage.html')

def login(request):
    return render(request, 'profile.html')

def history(request):
    return render(request, 'history.html')

def profile(request):
    return render(request, 'profile.html')
