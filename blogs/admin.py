from django.contrib import admin

from blogs.models import Blog, Category, Comment

class BlogAdmin(admin.ModelAdmin):
   prepopulated_fields = {'slug': ('title',)}
   list_display = ('title', 'author', 'created_at', 'updated_at','status', 'is_featured')
   search_fields = ('id', 'title', 'category__name', 'status')
   list_editable = ('is_featured',)
# Register your models here.
admin.site.register(Category)
admin.site.register(Blog, BlogAdmin)
admin.site.register(Comment)