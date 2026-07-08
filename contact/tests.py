from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.messages import get_messages

from .models import Contact
from .forms import ContactForm


class ContactFormTests(TestCase):
    """Tests for the Contact form."""

    def setUp(self):
        self.client = Client()
        self.contact_url = reverse('contact')

    def test_get_request_renders_form(self):
        """GET request should render the contact form."""
        response = self.client.get(self.contact_url)
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.context['form'], ContactForm)

    def test_valid_submission_creates_contact(self):
        """Valid form data should create a Contact record and redirect."""
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'general',
            'budget': '',
            'message': 'This is a test message.',
        }
        response = self.client.post(self.contact_url, data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Contact.objects.filter(email='test@example.com').exists())

        # Check success message
        messages = list(get_messages(response.wsgi_request))
        self.assertTrue(any(
            '24–48 hours' in str(m) for m in messages
        ))

    def test_invalid_submission_shows_errors(self):
        """Invalid form data should re-render with validation errors."""
        data = {
            'name': '',
            'email': 'not-an-email',
            'subject': '',
            'message': '',
        }
        response = self.client.post(self.contact_url, data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Contact.objects.exists())
        form = response.context['form']
        self.assertFormError(form, 'name', 'This field is required.')

    def test_required_fields(self):
        """Name, email, and message should be required."""
        response = self.client.post(self.contact_url, {
            'name': '',
            'email': '',
            'subject': 'general',
            'budget': '',
            'message': '',
        })
        self.assertEqual(response.status_code, 200)
        form = response.context['form']
        self.assertFormError(form, 'name', 'This field is required.')
        self.assertFormError(form, 'email', 'This field is required.')
        self.assertFormError(form, 'message', 'This field is required.')

    def test_subject_choices_are_validated(self):
        """Invalid subject choice should be rejected."""
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'invalid-subject',
            'message': 'Test message.',
        }
        response = self.client.post(self.contact_url, data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Contact.objects.exists())

    def test_contact_ordering_is_newest_first(self):
        """Contacts should be ordered by is_read descending, then created_at descending."""
        Contact.objects.create(name='Old', email='old@example.com', message='Old message')
        Contact.objects.create(name='New', email='new@example.com', message='New message')
        contacts = Contact.objects.all()
        self.assertEqual(contacts.first().name, 'New')


class ContactModelTests(TestCase):
    """Tests for the Contact model."""

    def test_str_representation(self):
        """String representation should include name and subject display."""
        contact = Contact.objects.create(
            name='John Doe',
            email='john@example.com',
            subject='project',
            message='I need a website.',
        )
        expected = 'John Doe — Project Quote'
        self.assertEqual(str(contact), expected)

    def test_default_is_read_is_false(self):
        """New contacts should be unread by default."""
        contact = Contact.objects.create(
            name='Jane Doe',
            email='jane@example.com',
            message='Hello!',
        )
        self.assertFalse(contact.is_read)

    def test_subject_choices_match(self):
        """All subject choices should be available on the model."""
        subject_choices = dict(Contact.SUBJECT_CHOICES)
        self.assertEqual(subject_choices['general'], 'General Inquiry')
        self.assertEqual(subject_choices['project'], 'Project Quote')
        self.assertEqual(subject_choices['collaboration'], 'Collaboration')
        self.assertEqual(subject_choices['support'], 'Support')
