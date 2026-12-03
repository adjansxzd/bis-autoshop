import re
import logging
import requests

from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle

from drf_spectacular.utils import extend_schema

from catalog.models import Product
from catalog.serializers import ProductSerializer

from .serializers import ChatRequestSerializer
from .llm import generate_answer
from .search import search_catalog
from .services import (
    get_car_context,
    get_shop_context,
)

logger = logging.getLogger(__name__)


class SupportThrottle(UserRateThrottle):
    scope = "support"
    rate = "10/min"


class SupportChatView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [SupportThrottle]

    @extend_schema(request=ChatRequestSerializer)
    def post(self, request):
        serializer = ChatRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data
        message = data["message"]
        language = data["language"]
        ru = language == "ru"
        text = message.lower()

        comparison = any(
            word in text for word in [
                "compare", "comparison", "versus",
                "сравни", "сравнение", "разница",
                "отличие"
            ]
        )
        shop = get_shop_context()

        suggestions = []

        def respond(answer, products=None,
                    needs_manager=False, mode="local"):
            return Response({
                "answer": answer,
                "products": products or [],
                "needs_manager": needs_manager,
                "mode": mode,
                "comparison": comparison,
                "suggestions": suggestions,
                "manager": {
                    "phone": shop["support_phone"],
                    "hours": "Mon-Sat 09:00-20:00",
                    "available_channel": "phone"
                }
            })

        # Explicit human-support requests bypass the model.
        manager_words = [
            "менеджер", "оператор",
            "живой человек", "не помог",
            "manager", "human support",
            "human agent", "not helpful"
        ]

        if any(word in text for word in manager_words):
            return respond(
                "Вы можете связаться с менеджером "
                "по указанному ниже телефону."
                if ru else
                "You can contact our manager using "
                "the phone number below.",
                needs_manager=True
            )

        # Verified delivery rules, without AI guessing.
        if any(word in text for word in [
            "доставк", "самовывоз", "delivery",
            "shipping", "pickup"
        ]):
            price = shop["courier_price"]
            free = shop["free_delivery_from"]

            return respond(
                f"Курьерская доставка стоит {price} ₸. "
                f"При заказе от {free} ₸ включительно "
                "доставка бесплатная. Самовывоз бесплатный."
                if ru else
                f"Courier delivery costs {price} KZT. "
                f"Delivery is free for orders of "
                f"{free} KZT or more. Pickup is free."
            )

        # Private order information stays outside the LLM.
        if any(word in text for word in [
            "статус заказа", "где мой заказ",
            "мой заказ", "track my order",
            "order status", "where is my order"
        ]):
            return respond(
                "Статус заказа доступен в разделе "
                "«Мои заказы» после входа в аккаунт."
                if ru else
                "Sign in and open My orders "
                "to check your order status."
            )

        # Server-side catalog filtering.
        search = search_catalog(
            message,
            data.get("car_id")
        )

        matched = search["products"]

        categories = {}

        for product in matched:
            category = product.category

            if category.id not in categories:
                categories[category.id] = {
                    "name": category.name_ru if ru else category.name_en,
                    "count": 0
                }

            categories[category.id]["count"] += 1

        if len(matched) > 3 and not comparison:
            for category in list(categories.values())[:6]:
                name = category["name"]
                prompt = name

                if search["budget"] is not None:
                    budget = search["budget"]
                    prompt += (
                        f" до {budget:.0f} тенге"
                        if ru else
                        f" under {budget:.0f} KZT"
                    )

                suggestions.append({
                    "label": f'{name} ({category["count"]})',
                    "prompt": prompt
                })

        candidates = [
            {
                "id": p.id,
                "sku": p.sku,
                "name": p.name_ru if ru else p.name_en,
                "brand": p.brand.name,
                "category": p.category.name_ru if ru else p.category.name_en,
                "price": str(p.price),
                "currency": "KZT",
                "stock": p.stock,
                "specs": p.specs,
                "matches_selected_car": (
                    True if search["car"] else None
                )
            }
            for p in matched[:8]
        ]

        context = {
            "shop": shop,
            "selected_car": get_car_context(
                data.get("car_id")
            ),
            "budget": (
                str(search["budget"])
                if search["budget"] is not None
                else None
            ),
            "total_matches": search["count"],
            "products": candidates
        }

        if search["budget"] is not None and not matched:
            return respond(
                "В указанном бюджете подходящих товаров не найдено. "
                "Попробуйте изменить бюджет или уточнить запрос."
                if ru else
                "No matching products were found within your budget. "
                "Try changing your budget or refining your request."
            )

        allowed_ids = {p["id"] for p in candidates}

        try:
            result = generate_answer(
                message=message,
                context=context,
                history=data.get("history", []),
                language=language
            )

            ids = [
                pk for pk in result["product_ids"]
                if pk in allowed_ids
            ]

            products = Product.objects.filter(
                pk__in=ids,
                is_active=True
            ).select_related(
                "brand", "category"
            ).prefetch_related("compatible_cars")

            return respond(
                result["answer"],
                ProductSerializer(
                    products,
                    many=True,
                    context={"request": request}
                ).data,
                result["needs_manager"],
                mode="ai"
            )

        except (
            requests.RequestException,
            ValueError,
            KeyError,
            TypeError
        ):
            logger.warning("AI provider unavailable", exc_info=True)

            products = Product.objects.filter(
                pk__in=allowed_ids,
                is_active=True
            )

            return respond(
                "ИИ временно недоступен. Вы можете "
                "посмотреть найденные товары или "
                "обратиться к менеджеру."
                if ru else
                "AI is temporarily unavailable. "
                "Browse matching products or "
                "contact our manager.",
                ProductSerializer(
                    products,
                    many=True,
                    context={"request": request}
                ).data,
                needs_manager=True,
                mode="fallback"
            )
