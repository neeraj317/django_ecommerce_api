
from django.shortcuts import render
from django.db import transaction

from rest_framework import generics, viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
    BasePermission,
    SAFE_METHODS,
)

from .models import Category, Product, Cart, CartItem
from .serializers import (
    RegisterSerializer,
    CategorySerializer,
    ProductSerializer,
    CartSerializer,
    CartItemSerializer,
    CheckoutSerializer,
    OrderSerializer,
)


# Admin can edit products; everyone can view them
class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return (
            request.method in SAFE_METHODS
            or bool(request.user and request.user.is_staff)
        )


# User Registration
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


# Category API
class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all().order_by("id")
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    pagination_class = None


# Product API
class ProductViewSet(viewsets.ModelViewSet):
    queryset = (
        Product.objects
        .filter(is_active=True)
        .select_related("category")
        .order_by("id")
    )

    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    lookup_field = "slug"
    pagination_class = None

    def get_queryset(self):
        queryset = super().get_queryset()

        category = self.request.query_params.get("category")
        search = self.request.query_params.get("search")

        if category:
            queryset = queryset.filter(category__slug=category)

        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset


# Shopping Cart API
class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return Response(CartSerializer(cart).data)

    def post(self, request):
        serializer = CartItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product = serializer.validated_data["product"]
        quantity = serializer.validated_data["quantity"]

        if quantity < 1:
            return Response(
                {"error": "Quantity must be at least 1."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if product.stock < quantity:
            return Response(
                {"error": "Not enough stock."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        cart, _ = Cart.objects.get_or_create(user=request.user)

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={"quantity": quantity},
        )

        if not created:
            if product.stock < item.quantity + quantity:
                return Response(
                    {"error": "Not enough stock."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            item.quantity += quantity
            item.save()

        return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)


# Cart Item Update and Delete
class CartItemDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            item = CartItem.objects.get(
                pk=pk,
                cart__user=request.user
            )
        except CartItem.DoesNotExist:
            return Response({"error": "Item not found."}, status=404)

        quantity = request.data.get("quantity")

        if not isinstance(quantity, int) or quantity < 1:
            return Response({"error": "Invalid quantity."}, status=400)

        if quantity > item.product.stock:
            return Response({"error": "Not enough stock."}, status=400)

        item.quantity = quantity
        item.save()

        return Response(CartSerializer(item.cart).data)

    def delete(self, request, pk):
        try:
            item = CartItem.objects.get(
                pk=pk,
                cart__user=request.user
            )
        except CartItem.DoesNotExist:
            return Response({"error": "Item not found."}, status=404)

        item.delete()

        return Response({"message": "Item removed."})


# Checkout API
class CheckoutView(generics.CreateAPIView):
    serializer_class = CheckoutSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            order = serializer.save()

        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED,
        )


# User Orders API
class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return request_orders(self.request.user)


def request_orders(user):
    from .models import Order

    return (
        Order.objects
        .filter(user=user)
        .prefetch_related("items")
        .order_by("-created_at")
    )


# Home Page
def home_page(request):
    return render(request, "home.html")
