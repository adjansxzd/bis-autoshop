from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.utils import extend_schema, inline_serializer
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework import serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.http import FileResponse, Http404
from django.urls import re_path
from django.views.generic import RedirectView
from django.views.static import serve as serve_file

from analytics.views import admin_page as analytics_page


@extend_schema(responses=inline_serializer("Health", {"status": serializers.CharField(), "service": serializers.CharField()}))
@api_view(["GET"])
@permission_classes([AllowAny])
def health(request):
    """Simple endpoint the frontend uses to show 'API connected'."""
    return Response({"status": "ok", "service": "bis-autoshop-api"})


def spa(request, *args, **kwargs):
    """The built Angular site: every page (/, /cart, /orders/5 …) gets index.html; Angular shows the right page."""
    index = settings.FRONTEND_DIST / "index.html"
    if not index.exists():
        raise Http404("Frontend is not built (npm run build in src/frontend).")
    return FileResponse(open(index, "rb"), content_type="text/html")


SPA_BUILT = (settings.FRONTEND_DIST / "index.html").exists()

urlpatterns = [
    path("api/support/", include("support.urls")),
    # with a built frontend "/" is the shop; in development it points to the API docs
    path("", spa if SPA_BUILT else RedirectView.as_view(url="/api/docs/", permanent=False)),
    path("admin/analytics/", admin.site.admin_view(analytics_page), name="admin-analytics"),  # staff only
    path("admin/", admin.site.urls),
    path("api/health/", health),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("catalog.urls")),
    path("api/", include("orders.urls")),
    path("api/", include("analytics.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger"),
]

# serve uploaded photos while developing (in production a static-file mapping does this, or SERVE_MEDIA=1)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
elif settings.SERVE_MEDIA:
    urlpatterns += [re_path(r"^media/(?P<path>.*)$", serve_file, {"document_root": settings.MEDIA_ROOT})]

# any other page address of the shop (/cart, /product/3 …) -> index.html; API/admin/media/static are not caught
if SPA_BUILT:
    urlpatterns += [re_path(r"^(?!api/|admin/|media/|static/)(?!.*\.[A-Za-z0-9]{1,8}/?$).*$", spa)]
