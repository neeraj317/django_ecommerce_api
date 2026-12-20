
from django.contrib import admin
from .models import (
    Category,
    Product,
    Cart,
    CartItem,
    Order,
    OrderItem,
    Payment,
    VisitorEvent,
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "stock", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("name", "sku")
    prepopulated_fields = {"slug": ("name",)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product_name", "unit_price", "quantity")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id", "user", "full_name", "total_amount", "status", "created_at"
    )
    list_filter = ("status", "created_at")
    search_fields = ("full_name", "user__username")
    inlines = [OrderItemInline]


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order",
        "amount",
        "currency",
        "status",
        "razorpay_order_id",
        "created_at",
    )
    list_filter = ("status", "currency", "created_at")
    search_fields = (
        "razorpay_order_id",
        "razorpay_payment_id",
        "order__id",
    )
    readonly_fields = (
        "razorpay_order_id",
        "razorpay_payment_id",
        "amount",
        "currency",
        "created_at",
        "updated_at",
    )


@admin.register(VisitorEvent)
class VisitorEventAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "event_type",
        "user",
        "product",
        "order",
        "page_path",
        "created_at",
    )
    list_filter = ("event_type", "created_at")
    search_fields = ("page_path", "session_key", "user__username")
    readonly_fields = ("created_at",)


admin.site.register(Cart)
admin.site.register(CartItem)
