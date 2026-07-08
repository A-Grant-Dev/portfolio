from django.contrib import admin
from django.utils.html import format_html
from .models import Contact


@admin.action(description='✅ Mark selected as read')
def mark_as_read(modeladmin, request, queryset):
    queryset.update(is_read=True)


@admin.action(description='⬜ Mark selected as unread')
def mark_as_unread(modeladmin, request, queryset):
    queryset.update(is_read=False)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read_badge', 'is_read', 'created_at']
    list_filter = ['is_read', 'subject', 'created_at']
    search_fields = ['name', 'email', 'message']
    list_editable = ['is_read']
    readonly_fields = ['created_at']
    actions = [mark_as_read, mark_as_unread]
    date_hierarchy = 'created_at'

    def is_read_badge(self, obj):
        if obj.is_read:
            return format_html(
                '<span style="color: #22c55e; font-weight: 600;">✅ Read</span>'
            )
        return format_html(
            '<span style="color: #ef4444; font-weight: 600;">🆕 New</span>'
        )
    is_read_badge.short_description = 'Status'
    is_read_badge.admin_order_field = 'is_read'
