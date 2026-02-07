
from django.http import HttpResponse
from django.shortcuts import render
from blogs.models import Blog, Category
from miscellaneous.models import About, SocialLink


def home(request):
    categories = Category.objects.all()
    featured_blogs = Blog.objects.filter(is_featured=True, status='published').order_by('updated_at')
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