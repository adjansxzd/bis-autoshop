"""Verified catalog filtering for AutoShop AI."""

import re
from decimal import Decimal

from catalog.models import Product, CarModel


STOP_WORDS = {
    "me", "please", "show", "all", "some",
    "want", "would", "like", "are", "what",
    "which", "available", "looking",
    "покажи", "все", "пожалуйста", "хочу",
    "машины", "машину", "авто", "подходящие",
    "совместимые", "доступные", "тысяч", "тыс",
    "для", "мне", "есть", "найди", "нужен",
    "нужна", "какие", "можно", "купить",
    "товар", "товары", "запчасти", "помоги",
    "подобрать", "автомобиля", "моего",
    "the", "for", "find", "need", "have",
    "you", "can", "with", "my", "help",
    "parts", "part", "products", "product",
    "car", "compatible", "under", "below",
    "than", "kzt", "тенге", "до"
}


def extract_budget(message):
    match = re.search(
        r"(?:до|under|below|up to|не дороже)\s*"
        r"(\d+(?:[ ,]\d{3})*)"
        r"(?:\s*(тысяч|тыс\.?|k)\b)?",
        message.lower()
    )

    if not match:
        return None

    amount = Decimal(
        re.sub(r"[ ,]", "", match.group(1))
    )

    if match.group(2):
        amount *= 1000

    return amount


def search_catalog(message, car_id=None):
    text = message.lower()
    budget = extract_budget(message)

    qs = Product.objects.filter(
        is_active=True,
        stock__gt=0
    ).select_related(
        "brand", "category"
    ).prefetch_related("compatible_cars")

    car = None

    if car_id:
        car = CarModel.objects.filter(
            pk=car_id
        ).first()

        if car:
            qs = qs.filter(
                compatible_cars=car
            ).distinct()

    if budget is not None:
        qs = qs.filter(price__lte=budget)

    words = set(re.findall(
        r"[\w-]{2,}", text
    )) - STOP_WORDS

    words = {
        word for word in words
        if not word.isdigit()
    }

    if car:
        words -= set(
            re.findall(
                r"[\w-]+",
                f"{car.make} {car.model}".lower()
            )
        )

    def score(product):
        searchable = " ".join([
            product.name_en,
            product.name_ru,
            product.brand.name,
            product.category.name_en,
            product.category.name_ru,
            product.sku,
            product.oem_numbers
        ]).lower()

        tokens = set(re.findall(
            r"[\w-]+", searchable
        ))

        return sum(
            word in tokens or (
                len(word) >= 4 and
                any(token.startswith(word) for token in tokens)
            )
            for word in words
        )

    products = list(qs.order_by("price"))

    if words:
        products = [
            p for p in products
            if score(p) > 0
        ]
        products.sort(
            key=lambda p: (-score(p), p.price)
        )

    return {
        "products": products,
        "budget": budget,
        "car": car,
        "count": len(products)
    }
