from os import name

from django.contrib import redirects
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_POST

from.models import Booking

# Create your views here.

def home(request):
    return render(request, 'home.html')

def signup(request):

    try:
        if request.method == 'POST':
            username = request.POST.get('username').strip()
            email = request.POST.get('email').strip()
            password1 = request.POST.get('password1')
            password2 = request.POST.get('password2')

            # 1. Validate that all fields are provided
            if not username or not email or not password1 or not password2:
                return render(
                    request,
                    'signup.html',
                    {'error': 'All fields are required.'}
                )

            # 2. Check whether username already exists
            if User.objects.filter(username=username).exists():
                return render(
                    request,
                    'signup.html',
                    {'error': 'Username already exists.'}
                )

            # 3. Check whether email already exists
            if User.objects.filter(email=email).exists():
                return render(
                    request,
                    'signup.html',
                    {'error': 'Email already registered.'}
                )

            # 4. Check whether both passwords match
            if password1 != password2:
                return render(
                    request,
                    'signup.html',
                    {'error': 'Passwords do not match.'}
                )

            # 5. Create the user using create_user so password is automatically hashed
            User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )
            messages.success(request, 'Account created successfully! Please sign in.')
            return redirect('/signin/')

        return render(request, 'signup.html')

    except Exception as e:
        print(f"Error: {str(e)}")
        return render(
            request,
            'signup.html',
            {'error': 'Unable to create account.'}
        )


def signin(request):
 
    try:
        if request.method == 'POST':
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '')

            if not username or not password :
                return render(
                                request,
                                'signin.html',
                                {'error': 'All fields are required.'}
                            )

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect('/')
    
            return render(
                request,
                'login.html',
                {'error': 'Invalid credentials.'}
            )

        return render(request, 'signin.html')

    except Exception as e:
        print(f"Error: {str(e)}")
        return render(
            request,
            'signin.html',
            {'error': 'Something went wrong. Please try again.'}
        )


@require_POST
def signout(request):

    logout(request)
    return redirect('/')



def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def gallery(request):
    return render(request, 'gallery.html')

def booking(request):
    if request.method == 'post':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        services = request.POST.get('services')

        Booking.objects.create(
            name=name,
            phone=phone,
            service=services
        )
        return redirect('booking')
    return render(request, 'booking.html')

def contact(request):
    return render(request, 'contact.html')

