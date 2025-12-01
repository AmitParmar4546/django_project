from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('quiz:home')
    
    return render(request, 'users/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if User.objects.filter(username=username).exists():
            return render(request, 'users/register.html', {'error': 'Username already exists'})
        
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('quiz:home')
    
    return render(request, 'users/register.html')

def logout_view(request):
    logout(request)
    return redirect('quiz:home')

@login_required
def dashboard(request):
    from quiz.models import UserSubmission
    submissions = UserSubmission.objects.filter(user=request.user).order_by('-submitted_at')[:10]
    context = {'submissions': submissions}
    return render(request, 'users/dashboard.html', context)
