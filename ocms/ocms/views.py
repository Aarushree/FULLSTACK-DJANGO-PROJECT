from django.shortcuts import render, redirect
from django.contrib.auth import login
from accounts.models import User

def home(request):
    return render(request, 'index.html')

def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        full_name = request.POST.get('full_name')
        password = request.POST.get('password')
        
        if User.objects.filter(email=email).exists():
            return render(request, 'signup.html', {'error': 'Email already registered.'})
            
        user = User.objects.create_user(email=email, password=password)
        user.full_name = full_name
        user.save()
        
        login(request, user)
        return redirect('/')
        
    return render(request, 'signup.html')

def courses_view(request):
    return render(request, 'courses.html')

def my_courses_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'my_courses.html')