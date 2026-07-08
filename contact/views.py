from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail

from .forms import ContactForm


def contact(request):
    """Display contact form and handle submissions."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            submission = form.save()

            # Send email notification
            subject = f"Portfolio Contact: {submission.get_subject_display()} — {submission.name}"
            message = (
                f"New contact form submission:\n\n"
                f"Name: {submission.name}\n"
                f"Email: {submission.email}\n"
                f"Subject: {submission.get_subject_display()}\n"
                f"Budget: {submission.budget or 'Not specified'}\n\n"
                f"Message:\n{submission.message}\n"
            )
            try:
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.CONTACT_EMAIL],
                    fail_silently=False,
                )
            except Exception:
                # Form saved to DB — email failure is non-critical
                pass

            messages.success(
                request,
                'Thanks for reaching out! I\'ll get back to you within 24–48 hours.'
            )
            return redirect('contact')
    else:
        form = ContactForm()

    context = {
        'form': form,
    }
    return render(request, 'portfolio/contact.html', context)
