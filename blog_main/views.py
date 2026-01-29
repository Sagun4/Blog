
from django.http import HttpResponse
from django.shortcuts import render
from blogs.models import Blog, Category


def home(request):
    categories = Category.objects.all()
    featured_blogs = Blog.objects.filter(is_featured=True, status='published').order_by('updated_at')
    recent_blogs = Blog.objects.filter(is_featured=False, status='published').order_by('-updated_at')
    context = {'categories': categories
                , 'featured_blogs': featured_blogs,
                'recent_blogs': recent_blogs}
    return render(request, 'home.html', context)