"""
URL configuration for config project.

See https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.generic import TemplateView

from portfolio.sitemaps import sitemaps

# Customize the default admin site
admin.site.site_title = 'Dax Salvator — Admin'
admin.site.site_header = 'Dax Salvator'
admin.site.index_title = 'Dashboard'

# Custom error handlers
handler404 = 'config.views.handler404'
handler500 = 'config.views.handler500'
handler403 = 'config.views.handler403'
handler400 = 'config.views.handler400'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('portfolio.urls')),
    path('blog/', include('blog.urls')),
    path('contact/', include('contact.urls')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
    path('robots.txt', TemplateView.as_view(
        template_name='robots.txt', content_type='text/plain'
    ), name='robots'),
]
