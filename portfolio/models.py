from django.db import models
from django.utils.text import slugify
from django.utils import timezone


class Technology(models.Model):
    """Reusable technology/tool used across projects."""
    name = models.CharField(max_length=100)
    icon_class = models.CharField(max_length=100, blank=True, help_text="CSS class or emoji for the tech icon")
    category = models.CharField(
        max_length=50,
        choices=[
            ('language', 'Language'),
            ('framework', 'Framework'),
            ('database', 'Database'),
            ('tool', 'Tool'),
            ('cloud', 'Cloud'),
            ('frontend', 'Frontend'),
            ('backend', 'Backend'),
        ],
        default='backend',
    )
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Technologies'

    def __str__(self):
        return self.name


class Project(models.Model):
    """Portfolio project with STAR case study fields."""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    thumbnail = models.ImageField(upload_to='projects/thumbnails/', blank=True)
    short_description = models.CharField(max_length=300, help_text="Brief overview shown on project cards")
    content = models.TextField(help_text="Full project description (Markdown supported)")
    technologies = models.ManyToManyField(Technology, related_name='projects', blank=True)
    live_url = models.URLField(blank=True, help_text="URL to the live project")
    github_url = models.URLField(blank=True, help_text="URL to the source code")
    featured = models.BooleanField(default=False, help_text="Show on the home page showcase")
    ai_assisted = models.BooleanField(default=False, help_text="Badge indicating AI-assisted development")
    challenge = models.TextField(blank=True, help_text="Situation / Challenge (STAR method)")
    solution = models.TextField(blank=True, help_text="Task / Action taken (STAR method)")
    results = models.TextField(blank=True, help_text="Result / Outcome with metrics (STAR method)")
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Testimonial(models.Model):
    """Client testimonial."""
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100, blank=True, help_text="e.g. CEO, Founder")
    company = models.CharField(max_length=200, blank=True)
    avatar = models.ImageField(upload_to='testimonials/avatars/', blank=True)
    content = models.TextField(help_text="The testimonial text")
    rating = models.PositiveSmallIntegerField(
        default=5,
        choices=[(i, str(i)) for i in range(1, 6)],
        help_text="Rating from 1 to 5 stars",
    )
    featured = models.BooleanField(default=False, help_text="Show on the home page")
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.name} — {self.company or self.title}"
