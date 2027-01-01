
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from store.models import Product

BASE_URL = "http://127.0.0.1:8000/static/images/"

products = {
    "Men T-Shirt": "men-t-shirt-front.jpg",
    "Men Shirt": "men-shirt-front.jpg",
    "Men Jeans": "men-jeans-front.jpg",
    "Men Hoodie": "men-hoodie-front.jpg",
    "Men Jacket": "	men-jacket-front.jpg",
    "Men Track Pant": "	men-track-pant-front.jpg",
    "Men Kurta": "men-kurta-fronwomen-jeanst.jpg",

    "Cotton Kurti": "cotton-kurti-front.jpg",
    "Designer Dress": "designer-dress-front.jpg",
    "Women Jeans": "women-jeans-front.jpg",
    "Cotton Leggings": "cotton-leggings-front.jpg",
    "Printed Top": "printed-top-front.jpg",
    "Ethnic Suit": "ethnic-suit-front.jpg",
    "Demo Kids Jacket": "Demo-kids-jacket-front.jpg",
    "Demo Kids Hoodie": "Demo-Kids-Hoodie-front.jpg",

   "Kids T-Shirt": "kids-t-shirt-front.jpg",
    "Kids Jeans": "kids-jeans-front.jpg",
    "Kids Shirt": "kids-shirt-front.jpg",
    "Kids Frock": "kids-frock-front.jpg",
    "Kids Hoodie": "kids-hoodie-front.jpg",
    "Kids Shorts": "kids-shorts-front.jpg",

    "Ladies Kurti": "ladies-kurti-front.jpg",
    "Ladies Dress": "ladies-dress-front.jpg",
    "Ladies Top": "ladies-top-front.jpg",
    "Ladies Jeans": "ladies-jeans-front.jpg",
    "Ladies Saree": "ladies-saree-front.jpg",
    "Ladies Leggings": "ladies-leggings-front.jpg",
    "Ladies Suit": "ladies-suit-front.jpg",
}

for name, filename in products.items():
    try:
        product = Product.objects.get(name=name)

        images = [
            f"{BASE_URL}{filename}-front.jpg",
            f"{BASE_URL}{filename}-back.jpg",
            f"{BASE_URL}{filename}-side.jpg",
        ]

        product.image_url = images[0]
        product.image_urls = images
        product.save()

        print("Updated:", name)

    except Product.DoesNotExist:
        print("Product not found:", name)

print("Image links updated!")
