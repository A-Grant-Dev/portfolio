from django.db import models
from django.utils.text import slugify
from django.utils import timezone


class BlogPost(models.Model):
    """Blog post with markdown content and publishing controls."""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    author = models.CharField(max_length=100, default='Dax Salvator')
    content = models.TextField(help_text="Full blog post content (Markdown supported)")
    excerpt = models.TextField(max_length=500, blank=True, help_text="Short summary for listing pages")
    cover_image = models.ImageField(upload_to='blog/covers/', blank=True)
    tags = models.CharField(max_length=500, blank=True, help_text="Comma-separated tags")
    published_at = models.DateTimeField(default=timezone.now)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_at']
        verbose_name_plural = 'Blog posts'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if not self.excerpt and self.content:
            self.excerpt = self.content[:300]
        super().save(*args, **kwargs)

    @property
    def tag_list(self):
        """Return tags as a list."""
        return [t.strip() for t in self.tags.split(',') if t.strip()]

    @property
    def reading_time(self):
        """Estimate reading time in minutes."""
        word_count = len(self.content.split())
        return max(1, round(word_count / 200))
