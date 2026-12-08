from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Category, Product, Cart

User = get_user_model()

class StoreAPITests(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Accessories", slug="accessories")
        self.product = Product.objects.create(
            category=self.category, name="Phone Case", slug="phone-case",
            sku="CASE-001", price="199.00", stock=10
        )

    def test_product_list_is_public(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_register_creates_cart(self):
        response = self.client.post("/api/auth/register/", {
            "username": "buyer1", "email": "buyer@example.com",
            "password": "StrongPass123!", "first_name": "Buyer"
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Cart.objects.filter(user__username="buyer1").exists())
