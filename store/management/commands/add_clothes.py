
from django.core.management.base import BaseCommand
from store.models import Category, Product


class Command(BaseCommand):
    help = "Add Gents, Ladies and Kids clothing products"

    def handle(self, *args, **kwargs):

        products = [
            # GENTS
            {
                "category": "Gents",
                "name": "Classic White T-Shirt",
                "sku": "ST-G001",
                "price": "599.00",
                "stock": 30,
                "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=600",
            },
            {
                "category": "Gents",
                "name": "Blue Denim Jeans",
                "sku": "ST-G002",
                "price": "1299.00",
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=600",
            },
            {
                "category": "Gents",
                "name": "Casual Shirt",
                "sku": "ST-G003",
                "price": "999.00",
                "stock": 25,
                "image_url": "https://images.unsplash.com/photo-1603252109303-2751441dd157?w=600",
            },
            {
                "category": "Gents",
                "name": "Black Hoodie",
                "sku": "ST-G004",
                "price": "1499.00",
                "stock": 15,
                "image_url": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=600",
            },

            # LADIES
            {
                "category": "Ladies",
                "name": "Summer Floral Dress",
                "sku": "ST-L001",
                "price": "1499.00",
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=600",
            },
            {
                "category": "Ladies",
                "name": "Casual Top",
                "sku": "ST-L002",
                "price": "699.00",
                "stock": 30,
                "image_url": "https://images.unsplash.com/photo-1551163943-3f6a855d1153?w=600",
            },
            {
                "category": "Ladies",
                "name": "Denim Jacket",
                "sku": "ST-L003",
                "price": "1799.00",
                "stock": 12,
                "image_url": "https://images.unsplash.com/photo-1543076447-215ad9ba6923?w=600",
            },
            {
                "category": "Ladies",
                "name": "Elegant Kurti",
                "sku": "ST-L004",
                "price": "999.00",
                "stock": 25,
                "image_url": "https://images.unsplash.com/photo-1583391733956-6c78276477e5?w=600",
            },

            # KIDS
            {
                "category": "Kids",
                "name": "Kids Printed T-Shirt",
                "sku": "ST-K001",
                "price": "399.00",
                "stock": 35,
                "image_url": "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=600",
            },
            {
                "category": "Kids",
                "name": "Kids Casual Dress",
                "sku": "ST-K002",
                "price": "799.00",
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=600",
            },
            {
                "category": "Kids",
                "name": "Kids Denim Outfit",
                "sku": "ST-K003",
                "price": "899.00",
                "stock": 18,
                "image_url": "https://images.unsplash.com/photo-1503919005314-30d93d07d823?w=600",
            },
            {
                "category": "Kids",
                "name": "Kids Winter Jacket",
                "sku": "ST-K004",
                "price": "1199.00",
                "stock": 15,
                "image_url": "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=600",
            },
        ]

        for item in products:
            category, _ = Category.objects.get_or_create(
                name=item["category"]
            )

            Product.objects.update_or_create(
                sku=item["sku"],
                defaults={
                    "category": category,
                    "name": item["name"],
                    "price": item["price"],
                    "stock": item["stock"],
                    "image_url": item["image_url"],
                    "description": item["name"] + " - STYLO fashion collection",
                    "is_active": True,
                },
            )

        self.stdout.write(
            self.style.SUCCESS("12 STYLO clothing products added successfully!")
        )
