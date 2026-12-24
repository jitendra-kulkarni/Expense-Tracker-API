from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status

# Create your tests here.

class ExpenseAPITestCase(APITestCase):

    def test_unautorized_user_cannot_access_expense(self):
        url = reverse("expense-list-create")

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )
