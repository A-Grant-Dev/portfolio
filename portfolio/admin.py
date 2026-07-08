from django.contrib import admin
from django.utils.html import format_html
from .models import Technology, Project, Testimonial


@admin.action(description='⭐ Mark selected as featured')
def mark_featured(modeladmin, request, queryset):
    queryset.update(featured=True)


@admin.action(description='⭐ Unmark selected as featured')
def mark_unfeatured(modeladmin, request, queryset):
    queryset.update(featured=False)


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'order']
    list_filter = ['category']
    search_fields = ['name']
    list_editable = ['order']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'featured_badge', 'featured', 'ai_assisted', 'tech_count', 'order', 'created_at']
    list_filter = ['featured', 'ai_assisted', 'technologies']
    search_fields = ['title', 'short_description']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['featured', 'ai_assisted', 'order']
    filter_horizontal = ['technologies']
    date_hierarchy = 'created_at'
    actions = [mark_featured, mark_unfeatured]
    fieldsets = [
        ('Overview', {
            'fields': ['title', 'slug', 'thumbnail', 'short_description', 'content'],
        }),
        ('Tech & Links', {
            'fields': ['technologies', 'live_url', 'github_url'],
        }),
        ('STAR Case Study', {
            'fields': ['challenge', 'solution', 'results'],
            'classes': ['collapse'],
        }),
        ('Meta', {
            'fields': ['featured', 'ai_assisted', 'order', 'created_at'],
        }),
    ]
    readonly_fields = ['created_at']

    def featured_badge(self, obj):
        if obj.featured:
            return format_html('<span style="color: #22c55e; font-weight: 600;">⭐ Featured</span>')
        return format_html('<span style="color: #64748b;">—</span>')
    featured_badge.short_description = 'Featured'
    featured_badge.admin_order_field = 'featured'

    def tech_count(self, obj):
        count = obj.technologies.count()
        return format_html('<span style="font-weight: 500;">{}</span>', count)
    tech_count.short_description = 'Techs'


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'rating_stars', 'featured', 'order']
    list_filter = ['rating', 'featured']
    search_fields = ['name', 'company', 'content']
    list_editable = ['featured', 'order']
    actions = [mark_featured, mark_unfeatured]

    def rating_stars(self, obj):
        stars = '⭐' * obj.rating
        return format_html('<span style="font-size: 0.875rem;">{}</span>', stars)
    rating_stars.short_description = 'Rating'
    rating_stars.admin_order_field = 'rating'
