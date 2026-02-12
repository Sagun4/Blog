from .models import Blog, Category, Comment
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q


# Create your views here.
def posts_by_category(request, category_id):
    posts = Blog.objects.filter(category__id=category_id, status='published')
    
    category = get_object_or_404(Category, id=category_id)
    
    context = {'posts': posts
               , 'category': category}
    return render(request, 'posts_by_category.html', context)

def blogs(request, slug):
    single_blog = get_object_or_404(Blog, slug=slug, status='published')
    if request.method == 'POST':
        comment = Comment()
        comment.user = request.user
        comment.blog =single_blog
        comment.comment_body = request.POST['comment_body']
        comment.save()
        return HttpResponseRedirect(request.path_info)
    comments = Blog.objects.filter(slug=slug, status='published').first().comments.all()
    
    comment_count = comments.count()
    context = {'single_blog': single_blog
               , 'comments': comments
               , 'comment_count': comment_count}
    return render(request, 'blogs.html', context)

def search(request):
    keyword = (request.GET.get('keyword') or '').strip()
    if not keyword:
        blogs = Blog.objects.none()
    else:
        blogs = Blog.objects.filter(
            Q(title__icontains=keyword)
            | Q(blog_body__icontains=keyword)
            | Q(short_description__icontains=keyword),
            status='published',
        )
    context = {'blogs': blogs, 'keyword': keyword}
    return render(request, 'search.html', context)
