from django.contrib.syndication.views import Feed
from django.urls import reverse
from .models import BlogPost


class BlogFeed(Feed):
    """RSS feed for published blog posts."""
    title = 'Dax Salvator — Blog'
    description = 'Articles about web development, Django, HTMX, AI-assisted coding, and modern full-stack practices.'
    link = '/blog/'

    def items(self):
        return BlogPost.objects.filter(is_published=True)[:10]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.excerpt or item.content[:300]

    def item_pubdate(self, item):
        return item.published_at

    def item_link(self, item):
        return reverse('blog_detail', args=[item.slug])

    def item_author_name(self, item):
        return item.author

    def item_categories(self, item):
        return item.tag_list
