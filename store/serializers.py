from django.contrib.auth import get_user_model
from django.db import transaction
from rest_framework import serializers

from .models import (
    Category,
    Product,
    Cart,
    CartItem,
    Order,
    OrderItem,
)

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "password",
            "first_name",
            "last_name",
        )
        read_only_fields = ("id",)

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Cart.objects.get_or_create(user=user)
        return user


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "name", "slug", "description")


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )

    class Meta:
        model = Product
        fields = (
            "id",
            "category",
            "category_name",
            "name",
            "slug",
            "description",
            "sku",
            "price",
            "stock",
            "image_url",
            "image_urls",
            "is_active",
            "created_at",
        )
        read_only_fields = ("id", "created_at")


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)

    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.filter(is_active=True),
        source="product",
        write_only=True,
    )

    line_total = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = CartItem
        fields = (
            "id",
            "product",
            "product_id",
            "quantity",
            "line_total",
        )


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ("id", "items", "total", "updated_at")

    def get_total(self, obj):
        return sum(
            item.line_total
            for item in obj.items.select_related("product")
        )


class OrderItemSerializer(serializers.ModelSerializer):
    line_total = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = OrderItem
        fields = (
            "id",
            "product",
            "product_name",
            "unit_price",
            "quantity",
            "line_total",
        )


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = (
            "id",
            "full_name",
            "phone",
            "address",
            "city",
            "postal_code",
            "status",
            "total_amount",
            "items",
            "created_at",
        )


class CheckoutSerializer(serializers.Serializer):
    full_name = serializers.CharField(max_length=160)
    phone = serializers.CharField(max_length=20)
    address = serializers.CharField()
    city = serializers.CharField(max_length=100)
    postal_code = serializers.CharField(max_length=12)

    def create(self, validated_data):
        user = self.context["request"].user

        with transaction.atomic():
            cart = Cart.objects.select_for_update().get(user=user)

            cart_items = list(
                cart.items.select_related("product")
            )

            if not cart_items:
                raise serializers.ValidationError(
                    "Your cart is empty."
                )

            total = 0

            for item in cart_items:
                product = Product.objects.select_for_update().get(
                    pk=item.product_id
                )

                if (
                    not product.is_active
                    or product.stock < item.quantity
                ):
                    raise serializers.ValidationError(
                        f"Insufficient stock for {product.name}."
                    )

                total += product.price * item.quantity

            order = Order.objects.create(
                user=user,
                total_amount=total,
                **validated_data,
            )

            for item in cart_items:
                product = Product.objects.select_for_update().get(
                    pk=item.product_id
                )

                product.stock -= item.quantity
                product.save(update_fields=["stock"])

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    product_name=product.name,
                    unit_price=product.price,
                    quantity=item.quantity,
                )

            cart.items.all().delete()

        return order