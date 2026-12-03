from catalog.models import Product, CarModel
from orders.models import Order
from orders.services import (
    COURIER_PRICE,
    FREE_DELIVERY_FROM,
    PICKUP_ADDRESS,
)


def get_catalog_context():
    products = (
        Product.objects
        .filter(is_active=True)
        .select_related("brand", "category")
        .prefetch_related("compatible_cars")
        .order_by("id")[:100]
    )

    return [
        {
            "id": p.id,
            "sku": p.sku,
            "name_en": p.name_en,
            "name_ru": p.name_ru,
            "brand": p.brand.name,
            "category": p.category.name_en,
            "price": str(p.price),
            "currency": "KZT",
            "stock": p.stock,
            "oem_numbers": p.oem_numbers,
            "specs": p.specs,
            "compatible_cars": [
                str(car)
                for car in p.compatible_cars.all()
            ],
        }
        for p in products
    ]


def get_car_context(car_id):
    if not car_id:
        return None

    car = CarModel.objects.filter(pk=car_id).first()

    if not car:
        return None

    return {
        "id": car.id,
        "make": car.make,
        "model": car.model,
        "year_from": car.year_from,
        "year_to": car.year_to,
    }


def get_order_context(user):
    if not user.is_authenticated:
        return []

    return list(
        Order.objects
        .filter(user=user)
        .order_by("-created_at")
        .values("id", "status", "delivery_method")[:5]
    )


def get_shop_context():
    return {
        "currency": "KZT",
        "courier_price": str(COURIER_PRICE),
        "free_delivery_from": str(FREE_DELIVERY_FROM),
        "pickup_address": PICKUP_ADDRESS,
        "pickup_price": "0",
        "online_payment_is_demo": True,
        "support_phone": "+7 727 355 20 20",
    }
