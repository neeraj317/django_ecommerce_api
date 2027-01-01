
from PIL import Image, ImageDraw, ImageFont
from store.models import Product
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

folder = "store/static/images"
os.makedirs(folder, exist_ok=True)

products = Product.objects.all()

for product in products:
    filename = product.name.lower().replace(" ", "-") + "-front.jpg"
    path = os.path.join(folder, filename)

    if os.path.exists(path):
        continue

    img = Image.new("RGB", (600, 750), "#f1f1f1")
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 34)
        small_font = ImageFont.truetype("arial.ttf", 23)
    except OSError:
        font = ImageFont.load_default()
        small_font = font

    draw.rounded_rectangle(
        (100, 90, 500, 650),
        radius=35,
        fill="#ffffff",
        outline="#dddddd",
        width=3
    )

    draw.text(
        (300, 300),
        product.name,
        fill="#222222",
        font=font,
        anchor="mm"
    )

    draw.text(
        (300, 380),
        "STYLO FASHION",
        fill="#777777",
        font=small_font,
        anchor="mm"
    )

    img.save(path, quality=90)

    product.image_url = (
        "http://127.0.0.1:8000/static/images/" + filename
    )
    product.save(update_fields=["image_url"])

    print("Created:", filename)

print("All dummy images generated!")

