
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    RegisterView,
    CategoryViewSet,
    ProductViewSet,
    CartView,
    CartItemDetailView,
    CheckoutView,
    OrderViewSet,
)

router = DefaultRouter()

router.register("categories", CategoryViewSet, basename="category")
router.register("products", ProductViewSet, basename="product")
router.register("orders", OrderViewSet, basename="order")

urlpatterns = [
    # Authentication
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Cart
    path("cart/", CartView.as_view(), name="cart"),
    path(
        "cart/items/<int:pk>/",
        CartItemDetailView.as_view(),
        name="cart-item-detail",
    ),

    # Checkout
    path("checkout/", CheckoutView.as_view(), name="checkout"),

    # Products, Categories and Orders
    path("", include(router.urls)),
]
