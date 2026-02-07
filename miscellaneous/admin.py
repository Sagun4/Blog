from django.contrib import admin

from miscellaneous.models import About, SocialLink

# Register your models here.

class AboutAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        count = About.objects.all().count()
        if count == 0:
            return True
        return False

admin.site.register(About, AboutAdmin) 


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("name", "url", "sort_order", "is_active")
    list_editable = ("sort_order", "is_active")
    search_fields = ("name", "url")