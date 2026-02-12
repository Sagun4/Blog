
from django.http import HttpResponse
from django.shortcuts import redirect, render
from blog_main.forms import RegistrationForm
from blogs.models import Blog, Category
from miscellaneous.models import About, SocialLink
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth

def home(request):
    categories = Category.objects.all()
    featured_blogs = Blog.objects.filter(is_featured=True, status='published').order_by('-updated_at')
    recent_blogs = Blog.objects.filter(is_featured=False, status='published').order_by('-updated_at')
    

    try:
        about = About.objects.get()
    except :
        about = None
   


    social_links = SocialLink.objects.filter(is_active=True).order_by("sort_order", "name")

    context = {
        'categories': categories,
        'featured_blogs': featured_blogs,
        'recent_blogs': recent_blogs,
        'about': about,
        'social_links': social_links,
    }
    return render(request, 'home.html', context)

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RegistrationForm()
    context = {'form': form}
    return render(request, 'register.html', context)

def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request,request.POST)
        if form.is_valid():
            # Perform login logic here
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = auth.authenticate(username=username, password=password)
            if user is not None:
                auth.login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    context = {'form': form,}
    return render(request, 'login.html', context)


def logout(request):
    auth.logout(request)
    return redirect('home')