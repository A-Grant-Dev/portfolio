from django.db import models


class Contact(models.Model):
    """Contact form submission."""
    SUBJECT_CHOICES = [
        ('general', 'General Inquiry'),
        ('project', 'Project Quote'),
        ('collaboration', 'Collaboration'),
        ('support', 'Support'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField()
    budget = models.CharField(max_length=100, blank=True, help_text="Optional budget range")
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_read', '-created_at']

    def __str__(self):
        return f"{self.name} — {self.get_subject_display()}"
