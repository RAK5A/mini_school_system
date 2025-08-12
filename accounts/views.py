from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from enrollments.decorators import login_required

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None and user.is_superuser:  # Only allow admin to login
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials or not an admin user")
    
    return render(request, 'account/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')