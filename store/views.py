from django.shortcuts import get_object_or_404
from django.db import transaction
from django.shortcuts import render
from django.shortcuts import render
from rest_framework import generics, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema
from .models import Category, Product, Cart, CartItem, Order
from .serializers import (
    RegisterSerializer, CategorySerializer, ProductSerializer,
    CartSerializer, CartItemSerializer, OrderSerializer, CheckoutSerializer,
)
from .permissions import IsAdminOrReadOnly


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True).select_related("category")
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    lookup_field = "slug"

    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.query_params.get("category")
        search = self.request.query_params.get("search")
        if category:
            qs = qs.filter(category__slug=category)
        if search:
            qs = qs.filter(name__icontains=search)
        return qs


class CartView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return Response(CartSerializer(cart).data)

    @extend_schema(request=CartItemSerializer, responses={200: CartSerializer})
    def post(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        serializer = CartItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.validated_data["product"]
        quantity = serializer.validated_data["quantity"]
        if quantity > product.stock:
            return Response({"detail": "Requested quantity is not available."}, status=400)
        item, created = CartItem.objects.get_or_create(
            cart=cart, product=product, defaults={"quantity": quantity}
        )
        if not created:
            item.quantity += quantity
            if item.quantity > product.stock:
                return Response({"detail": "Requested quantity exceeds available stock."}, status=400)
            item.save(update_fields=["quantity"])
        return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)


class CartItemDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request, pk):
        item = get_object_or_404(CartItem, pk=pk, cart__user=request.user)
        quantity = request.data.get("quantity")
        if not isinstance(quantity, int) or quantity < 1:
            return Response({"detail": "quantity must be a positive integer."}, status=400)
        if quantity > item.product.stock:
            return Response({"detail": "Requested quantity is not available."}, status=400)
        item.quantity = quantity
        item.save(update_fields=["quantity"])
        return Response(CartSerializer(item.cart).data)

    def delete(self, request, pk):
        item = get_object_or_404(CartItem, pk=pk, cart__user=request.user)
        cart = item.cart
        item.delete()
        return Response(CartSerializer(cart).data)


class CheckoutView(generics.CreateAPIView):
    serializer_class = CheckoutSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["request"] = self.request
        return context

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            with transaction.atomic():
                order = serializer.save()
        except Cart.DoesNotExist:
            return Response({"detail": "Cart not found."}, status=400)
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related("items")

def home_page(request):
    return render(request, "home.html")


def home_page(request):

    products = [
        {
            "id": 1,
            "name": "Men's Running Shoes",
            "category": "Fashion",
            "price": 1499,
            "description": "Comfortable and stylish shoes for everyday use.",
            "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600"
        },
        {
            "id": 2,
            "name": "Smart Watch",
            "category": "Electronics",
            "price": 2499,
            "description": "Modern smartwatch with a stylish design.",
            "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600"
        },
        {
            "id": 3,
            "name": "Wireless Headphones",
            "category": "Electronics",
            "price": 1999,
            "description": "Enjoy high-quality sound and music.",
            "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600"
        },
        {
            "id": 4,
            "name": "Classic Backpack",
            "category": "Accessories",
            "price": 999,
            "description": "A spacious backpack for travel and college.",
            "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600"
        },
        {
            "id": 5,
            "name": "Men's Sunglasses",
            "category": "Fashion",
            "price": 799,
            "description": "Trendy sunglasses for everyday fashion.",
            "image": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=600"
        },
        {
            "id": 6,
            "name": "Digital Camera",
            "category": "Electronics",
            "price": 12999,
            "description": "Capture your favourite moments in style.",
            "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=600"
        }
    ]

    return render(request, "home.html", {
        "products": products
    })
