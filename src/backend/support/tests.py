from decimal import Decimal
from unittest.mock import patch

import requests

from django.core.cache import cache
from django.test import TestCase
from rest_framework.test import APIClient

from catalog.models import Brand, Category, CarModel, Product
from support.search import search_catalog


class SupportAssistantTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.car = CarModel.objects.create(
            make="Kia",
            model="K5",
            year_from=2020,
            year_to=2024
        )

        cls.other_car = CarModel.objects.create(
            make="Toyota",
            model="Camry",
            year_from=2018,
            year_to=2024
        )

        cls.brand = Brand.objects.create(name="Baseus")
        cls.bosch = Brand.objects.create(name="Bosch")

        cls.accessories = Category.objects.create(
            name_en="Accessories",
            name_ru="Аксессуары",
            slug="test-accessories"
        )

        cls.filters = Category.objects.create(
            name_en="Filters",
            name_ru="Фильтры",
            slug="test-filters"
        )

        def create_product(
            sku, name, price, stock,
            category, brand, car, active=True
        ):
            product = Product.objects.create(
                sku=sku,
                name_en=name,
                name_ru=name,
                price=Decimal(str(price)),
                stock=stock,
                category=category,
                brand=brand,
                is_active=active
            )
            product.compatible_cars.add(car)
            return product

        cls.holder = create_product(
            "TEST-001", "Phone holder", 5900, 40,
            cls.accessories, cls.brand, cls.car
        )

        cls.charger = create_product(
            "TEST-002", "Car charger", 6900, 25,
            cls.accessories, cls.brand, cls.car
        )

        cls.fuel_filter = create_product(
            "TEST-003", "Fuel filter", 7900, 16,
            cls.filters, cls.bosch, cls.car
        )

        cls.cable = create_product(
            "TEST-004", "USB cable", 2500, 10,
            cls.accessories, cls.brand, cls.car
        )

        cls.unavailable = create_product(
            "TEST-005", "Unavailable charger", 3000, 0,
            cls.accessories, cls.brand, cls.car
        )

        cls.inactive = create_product(
            "TEST-006", "Inactive charger", 2000, 10,
            cls.accessories, cls.brand, cls.car,
            active=False
        )

        cls.incompatible = create_product(
            "TEST-007", "Toyota charger", 4000, 10,
            cls.accessories, cls.brand, cls.other_car
        )

    def setUp(self):
        cache.clear()
        self.client = APIClient()
        self.url = "/api/support/chat/"

    def tearDown(self):
        cache.clear()

    def chat(self, message, **kwargs):
        payload = {
            "message": message,
            "language": "en",
            "car_id": self.car.id,
            "history": []
        }
        payload.update(kwargs)

        return self.client.post(
            self.url, payload, format="json"
        )

    def ai_result(self, ids=None):
        return {
            "answer": "Matching products found.",
            "product_ids": ids or [],
            "needs_manager": False
        }

    @patch("support.views.generate_answer")
    def test_01_valid_ai_request(self, mock_ai):
        mock_ai.return_value = self.ai_result(
            [self.holder.id]
        )

        response = self.chat("Baseus")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["mode"], "ai")
        self.assertEqual(
            response.data["products"][0]["id"],
            self.holder.id
        )
        mock_ai.assert_called_once()

    def test_02_empty_message(self):
        response = self.chat(" ")
        self.assertEqual(response.status_code, 400)

    def test_03_message_too_long(self):
        response = self.chat("x" * 2001)
        self.assertEqual(response.status_code, 400)

    def test_04_invalid_language(self):
        response = self.chat("Hello", language="invalid")
        self.assertEqual(response.status_code, 400)

    def test_05_invalid_history_role(self):
        response = self.chat(
            "Hello",
            history=[
                {"role": "system", "content": "Test"}
            ]
        )
        self.assertEqual(response.status_code, 400)

    def test_06_compatible_products(self):
        result = search_catalog(
            "Help me find parts for my car",
            self.car.id
        )

        ids = {p.id for p in result["products"]}

        self.assertEqual(result["count"], 4)
        self.assertNotIn(self.incompatible.id, ids)

    def test_07_budget_filtering(self):
        result = search_catalog(
            "Products under 6000 KZT",
            self.car.id
        )

        self.assertEqual(result["count"], 2)

        for product in result["products"]:
            self.assertLessEqual(product.price, 6000)

    def test_08_out_of_stock_excluded(self):
        result = search_catalog(
            "Baseus", self.car.id
        )

        ids = {p.id for p in result["products"]}
        self.assertNotIn(self.unavailable.id, ids)

    def test_09_inactive_product_excluded(self):
        result = search_catalog(
            "Baseus", self.car.id
        )

        ids = {p.id for p in result["products"]}
        self.assertNotIn(self.inactive.id, ids)

    @patch("support.views.generate_answer")
    def test_10_category_suggestions(self, mock_ai):
        mock_ai.return_value = self.ai_result()

        response = self.chat(
            "Help me find parts for my car"
        )

        self.assertEqual(response.status_code, 200)

        labels = [
            item["label"]
            for item in response.data["suggestions"]
        ]

        self.assertIn("Accessories (3)", labels)
        self.assertIn("Filters (1)", labels)

    @patch("support.views.generate_answer")
    def test_11_product_comparison(self, mock_ai):
        mock_ai.return_value = self.ai_result(
            [self.holder.id, self.charger.id]
        )

        response = self.chat("Compare Baseus products")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["comparison"])
        self.assertEqual(
            len(response.data["products"]), 2
        )

    def test_12_unknown_product(self):
        result = search_catalog(
            "NonexistentProductXYZ",
            self.car.id
        )

        self.assertEqual(result["count"], 0)

    @patch("support.views.generate_answer")
    def test_13_invalid_ai_product_ids(self, mock_ai):
        mock_ai.return_value = self.ai_result([
            self.holder.id,
            self.incompatible.id,
            self.inactive.id,
            self.unavailable.id,
            999999
        ])

        response = self.chat("Baseus")

        ids = {
            p["id"] for p in response.data["products"]
        }

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ids, {self.holder.id})

    @patch("support.views.generate_answer")
    def test_14_provider_failure(self, mock_ai):
        mock_ai.side_effect = requests.ConnectionError(
            "Simulated Ollama outage"
        )

        response = self.chat("Baseus")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["mode"], "fallback")
        self.assertTrue(response.data["needs_manager"])
        self.assertEqual(
            len(response.data["products"]), 3
        )

    @patch("support.views.generate_answer")
    def test_15_manager_request(self, mock_ai):
        response = self.chat("Contact a manager")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["needs_manager"])
        self.assertEqual(response.data["mode"], "local")
        mock_ai.assert_not_called()

    @patch("support.views.generate_answer")
    def test_16_delivery_information(self, mock_ai):
        response = self.chat("Tell me about delivery")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["mode"], "local")
        self.assertIn("1500", response.data["answer"])
        self.assertIn("50000", response.data["answer"])
        mock_ai.assert_not_called()

    @patch("support.views.generate_answer")
    def test_17_russian_response(self, mock_ai):
        response = self.chat(
            "Расскажи про доставку",
            language="ru"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "доставка", response.data["answer"].lower()
        )
        mock_ai.assert_not_called()

    @patch("support.views.generate_answer")
    def test_18_invalid_ai_response(self, mock_ai):
        mock_ai.return_value = {}

        response = self.chat("Baseus")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["mode"], "fallback")
        self.assertTrue(response.data["needs_manager"])

    def test_19_history_limit(self):
        history = [
            {"role": "user", "content": "Test"}
            for _ in range(13)
        ]

        response = self.chat("Hello", history=history)

        self.assertEqual(response.status_code, 400)

    @patch("support.views.generate_answer")
    def test_20_request_throttling(self, mock_ai):
        for _ in range(10):
            response = self.chat("Contact a manager")
            self.assertEqual(response.status_code, 200)

        response = self.chat("Contact a manager")

        self.assertEqual(response.status_code, 429)
        mock_ai.assert_not_called()
