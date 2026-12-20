from django.core.management.base import BaseCommand
from store.models import Category, Product


class Command(BaseCommand):
    help = "Add sample STYLO clothing products"

    def handle(self, *args, **kwargs):
        products = [
            {
                "category": "Men",
                "name": "Classic White T-Shirt",
                "sku": "ST-M001",
                "price": "599.00",
                "stock": 30,
                "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=700",
                "description": "Comfortable everyday cotton t-shirt.",
            },
            {
                "category": "Men",
                "name": "Casual Denim Jeans",
                "sku": "ST-M002",
                "price": "1299.00",
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=700",
                "description": "Classic blue denim jeans.",
            },
            {
                "category": "Men",
                "name": "Premium Casual Shirt",
                "sku": "ST-M003",
                "price": "999.00",
                "stock": 25,
                "image_url": "https://images.unsplash.com/photo-1598033129183-c4f50c736f10?w=700",
                "description": "Smart casual shirt for everyday style.",
            },
            {
                "category": "Women",
                "name": "Summer Fashion Dress",
                "sku": "ST-W001",
                "price": "1499.00",
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=700",
                "description": "Elegant modern summer fashion.",
            },
            {
                "category": "Women",
                "name": "Casual Women's Top",
                "sku": "ST-W002",
                "price": "799.00",
                "stock": 25,
                "image_url": "https://images.unsplash.com/photo-1551163943-3f6a855d1153?w=700",
                "description": "Easy-to-style casual top.",
            },
            {
                "category": "Women",
                "name": "Classic Denim Jacket",
                "sku": "ST-W003",
                "price": "1799.00",
                "stock": 15,
                "image_url": "https://images.unsplash.com/photo-1543076447-215ad9ba6923?w=700",
                "description": "A stylish denim jacket.",
            },
            {
                "category": "Accessories",
                "name": "Everyday Fashion Bag",
                "sku": "ST-A001",
                "price": "1199.00",
                "stock": 15,
                "image_url": "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=700",
                "description": "A practical everyday fashion bag.",
            },
            {
                "category": "Accessories",
                "name": "Classic Sneakers",
                "sku": "ST-A002",
                "price": "1999.00",
                "stock": 18,
                "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=700",
                "description": "Comfortable everyday sneakers.",
            },
        ]

        for item in products:
            category, _ = Category.objects.get_or_create(
                name=item["category"],
                defaults={"slug": item["category"].lower()},
            )

            Product.objects.update_or_create(
                sku=item["sku"],
                defaults={
                    "category": category,
                    "name": item["name"],
                    "slug": item["sku"].lower(),
                    "description": item["description"],
                    "price": item["price"],
                    "stock": item["stock"],
                    "image_url": item["image_url"],
                    "is_active": True,
                },
            )

        self.stdout.write(self.style.SUCCESS("STYLO clothing products added!"))