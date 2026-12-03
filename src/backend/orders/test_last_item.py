from django.contrib.auth import get_user_model
from django.core.management import call_command
from rest_framework.test import APITestCase, APIClient

from catalog.models import Product
from inventory.models import WarehouseStock, StockMovement
from inventory.services import get_main_warehouse, sync_product_stock
from orders.models import Order, CartItem

User = get_user_model()


class LastItemTests(APITestCase):

    @classmethod
    def setUpTestData(cls):
        call_command("seed", verbosity=0)

    def setUp(self):
        self.product = Product.objects.get(sku="BR-001")
        self.warehouse = get_main_warehouse()

        WarehouseStock.objects.filter(
            product=self.product
        ).update(quantity=0)

        WarehouseStock.objects.filter(
            warehouse=self.warehouse,
            product=self.product
        ).update(quantity=1)

        sync_product_stock(self.product.pk)

        self.customer = User.objects.get(username="customer")
        self.client.force_authenticate(user=self.customer)

        self.body = {
            "shipping_address": "Almaty, Abay 5",
            "phone": "+77001234567",
            "delivery_method": "courier",
            "payment_method": "cash",
        }

    def stock(self):
        return WarehouseStock.objects.get(
            warehouse=self.warehouse,
            product=self.product
        ).quantity

    def add(self, quantity=1, client=None):
        client = client or self.client
        return client.post(
            "/api/cart/items/",
            {
                "product_id": self.product.pk,
                "quantity": quantity,
            },
            format="json",
        )

    def checkout(self, client=None):
        client = client or self.client
        return client.post(
            "/api/orders/checkout/",
            self.body,
            format="json",
        )

    def buy_last(self):
        self.assertEqual(self.add().status_code, 201)
        response = self.checkout()
        self.assertEqual(response.status_code, 201, response.data)
        return response.data["id"]

    def test_01_add_last_item(self):
        self.assertEqual(self.add().status_code, 201)
        self.assertEqual(self.stock(), 1)

    def test_02_reject_quantity_above_stock(self):
        response = self.add(2)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.stock(), 1)
        self.assertFalse(CartItem.objects.filter(
            cart__user=self.customer,
            product=self.product
        ).exists())

    def test_03_purchase_reduces_stock_to_zero(self):
        order_id = self.buy_last()
        self.product.refresh_from_db()

        self.assertEqual(self.stock(), 0)
        self.assertEqual(self.product.stock, 0)
        self.assertEqual(StockMovement.objects.filter(
            order_id=order_id,
            movement_type="sale",
            product=self.product
        ).count(), 1)

    def test_04_cannot_add_after_sellout(self):
        self.buy_last()
        self.assertEqual(self.add().status_code, 400)
        self.assertEqual(self.stock(), 0)

    def test_05_two_customers_one_item(self):
        second_user = User.objects.create_user(
            username="last_item_customer",
            email="last-item@example.com"
        )
        second_client = APIClient()
        second_client.force_authenticate(user=second_user)

        self.assertEqual(self.add().status_code, 201)
        self.assertEqual(
            self.add(client=second_client).status_code, 201
        )

        before = Order.objects.count()

        first = self.checkout()
        second = self.checkout(client=second_client)

        self.assertEqual(first.status_code, 201, first.data)
        self.assertEqual(second.status_code, 400, second.data)
        self.assertIn("stock", second.data)
        self.assertEqual(Order.objects.count(), before + 1)
        self.assertEqual(self.stock(), 0)

    def test_06_failed_checkout_preserves_cart(self):
        self.assertEqual(self.add().status_code, 201)

        WarehouseStock.objects.filter(
            warehouse=self.warehouse,
            product=self.product
        ).update(quantity=0)

        sync_product_stock(self.product.pk)

        before = Order.objects.count()
        response = self.checkout()

        self.assertEqual(response.status_code, 400)
        self.assertIn("stock", response.data)
        self.assertEqual(Order.objects.count(), before)

        item = CartItem.objects.get(
            cart__user=self.customer,
            product=self.product
        )
        self.assertEqual(item.quantity, 1)

    def test_07_cancellation_restores_last_item(self):
        order_id = self.buy_last()

        response = self.client.post(
            f"/api/orders/{order_id}/cancel/",
            {"reason": "Test cancellation"},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.stock(), 1)

        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 1)
        self.assertEqual(self.add().status_code, 201)

    def test_08_repeated_cancel_does_not_duplicate_stock(self):
        order_id = self.buy_last()
        url = f"/api/orders/{order_id}/cancel/"

        first = self.client.post(url, {}, format="json")
        second = self.client.post(url, {}, format="json")

        self.assertEqual(first.status_code, 200)
        self.assertIn(second.status_code, [200, 400])
        self.assertEqual(self.stock(), 1)

        self.assertEqual(StockMovement.objects.filter(
            order_id=order_id,
            movement_type="return",
            product=self.product
        ).count(), 1)
