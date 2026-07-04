from django.test import TestCase
from django.urls import reverse

from home.models import Contact


class ContactViewTests(TestCase):
    def test_contact_form_saves_a_message(self):
        response = self.client.post(
            reverse('contact'),
            {
                'name': 'Aarav',
                'email': 'aarav@example.com',
                'phone': '9876543210',
                'desc': 'Hello from the test suite',
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Contact.objects.count(), 1)
        self.assertEqual(Contact.objects.first().name, 'Aarav')
