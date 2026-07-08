from django import forms
from .models import Contact


class ContactForm(forms.ModelForm):
    """Form for contact page submissions."""

    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'budget', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your name',
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-slate-900 dark:text-white focus:ring-2 focus:ring-primary/50 focus:border-primary outline-none transition-colors',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'you@example.com',
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-slate-900 dark:text-white focus:ring-2 focus:ring-primary/50 focus:border-primary outline-none transition-colors',
            }),
            'subject': forms.Select(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-slate-900 dark:text-white focus:ring-2 focus:ring-primary/50 focus:border-primary outline-none transition-colors',
            }),
            'budget': forms.TextInput(attrs={
                'placeholder': 'e.g. $1k–$5k (optional)',
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-slate-900 dark:text-white focus:ring-2 focus:ring-primary/50 focus:border-primary outline-none transition-colors',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Tell me about your project...',
                'rows': 6,
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-slate-900 dark:text-white focus:ring-2 focus:ring-primary/50 focus:border-primary outline-none transition-colors resize-y',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].label = 'Name'
        self.fields['email'].label = 'Email Address'
        self.fields['subject'].label = 'Subject'
        self.fields['budget'].label = 'Budget (optional)'
        self.fields['message'].label = 'Message'
        self.fields['subject'].empty_label = 'Select a subject...'
