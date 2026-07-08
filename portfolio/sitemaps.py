from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from blog.models import BlogPost
from .models import Project


class StaticViewSitemap(Sitemap):
    """Sitemap for static pages."""
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return ['home', 'services', 'about', 'project_list', 'blog_list', 'contact']

    def location(self, item):
        return reverse(f'portfolio:{item}') if item in ['home', 'services', 'about', 'project_list'] else reverse(item)


class ProjectSitemap(Sitemap):
    """Sitemap for project case study pages."""
    priority = 0.9
    changefreq = 'monthly'

    def items(self):
        return Project.objects.all()

    def lastmod(self, obj):
        return obj.updated_at


class BlogSitemap(Sitemap):
    """Sitemap for blog posts."""
    priority = 0.7
    changefreq = 'weekly'

    def items(self):
        return BlogPost.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse('blog_detail', args=[obj.slug])


sitemaps = {
    'static': StaticViewSitemap,
    'projects': ProjectSitemap,
    'blog': BlogSitemap,
}
