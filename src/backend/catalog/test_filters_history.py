from django.contrib.auth import get_user_model
from django.core.management import call_command
from rest_framework.test import APITestCase

from catalog.models import Product
from orders.services import place_order


class FiltersHistoryTests(APITestCase):

    @classmethod
    def setUpTestData(cls):
        call_command("seed", verbosity=0)
        cls.product = Product.objects.get(sku="BR-001")
        cls.customer = get_user_model().objects.create_user(
            username="filters_test_customer",
            password="TestPassword123!"
        )
        cls.order = place_order(
            cls.customer,
            [(cls.product, 1)],
            "Almaty",
            "+77001234567"
        )

    def test_combined_product_filters(self):
        p = self.product
        response = self.client.get("/api/products/", {
            "category": p.category.slug,
            "brand": p.brand_id,
            "min_price": str(p.price),
            "max_price": str(p.price),
        })
        self.assertEqual(response.status_code, 200)
        expected = Product.objects.filter(
            is_active=True,
            category=p.category,
            brand=p.brand,
            price=p.price
        )
        self.assertEqual(response.data["count"], expected.count())
        self.assertIn(p.id, [
            item["id"] for item in response.data["results"]
        ])

    def test_exact_price_boundary(self):
        price = self.product.price
        response = self.client.get("/api/products/", {
            "min_price": str(price),
            "max_price": str(price),
        })
        self.assertEqual(response.status_code, 200)
        self.assertGreater(response.data["count"], 0)
        for item in response.data["results"]:
            self.assertEqual(float(item["price"]), float(price))

    def test_order_search_combined_with_status(self):
        self.client.force_authenticate(user=self.customer)
        response = self.client.get("/api/orders/", {
            "q": self.product.sku.lower(),
            "status": "new",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(
            response.data["results"][0]["id"], self.order.id
        )

        response = self.client.get("/api/orders/", {
            "q": self.product.sku,
            "status": "cancelled",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 0)

    def test_order_search_no_results(self):
        self.client.force_authenticate(user=self.customer)
        response = self.client.get("/api/orders/", {
            "q": "NONEXISTENT-99999",
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 0)
        self.assertEqual(response.data["results"], [])

    def test_invalid_price_range_is_rejected(self):
        response = self.client.get("/api/products/", {
            "min_price": 50000,
            "max_price": 10000,
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn("max_price", response.data)
