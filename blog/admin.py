from django.contrib import admin
from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'is_published', 'published_at', 'reading_time']
    list_filter = ['is_published', 'author', 'published_at']
    search_fields = ['title', 'content', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['is_published']
    fieldsets = [
        ('Content', {
            'fields': ['title', 'slug', 'author', 'content', 'excerpt'],
        }),
        ('Media & Meta', {
            'fields': ['cover_image', 'tags', 'is_published', 'published_at'],
        }),
    ]
    readonly_fields = ['reading_time']
