# Shop API — Django E-Commerce REST API

A portfolio-ready e-commerce backend built with **Python, Django, Django REST Framework, MySQL, JWT authentication, and Swagger/OpenAPI**.

## Features

- JWT access and refresh tokens
- Customer registration
- Product and category catalogue
- Product search and category filtering
- Admin-only product/category management through Django Admin
- Authenticated shopping cart (add, update, remove)
- Checkout with stock validation and database transaction
- Customer order history
- Swagger UI and ReDoc API documentation
- Pagination and basic API tests
- SQLite for quick local setup; MySQL configuration for production-style setup

> This is a backend portfolio project. It does not include a frontend, real payment processing, shipping integration, email notifications, or production deployment configuration.

## Tech stack

- Python 3.10+
- Django 5
- Django REST Framework
- Simple JWT
- MySQL 8+ (PyMySQL driver)
- drf-spectacular (Swagger/OpenAPI)

## Project structure

```text
django_ecommerce_api/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── permissions.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .env.example
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

## 1. Local setup

```bash
# Create and activate a virtual environment
python -m venv .venv

# Windows PowerShell
.venv\\Scripts\\Activate.ps1

# macOS / Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create your environment file
# Windows: copy .env.example .env
# macOS/Linux: cp .env.example .env
```

For the quickest first run, set `DB_ENGINE=sqlite` in `.env`. SQLite is the default if the variable is missing.

## 2. MySQL setup

Create a database and user in MySQL:

```sql
CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'shop_user'@'localhost' IDENTIFIED BY 'use-a-strong-password';
GRANT ALL PRIVILEGES ON ecommerce_db.* TO 'shop_user'@'localhost';
FLUSH PRIVILEGES;
```

Update `.env`:

```env
DB_ENGINE=mysql
DB_NAME=ecommerce_db
DB_USER=shop_user
DB_PASSWORD=use-a-strong-password
DB_HOST=127.0.0.1
DB_PORT=3306
```

Never commit `.env` or real credentials to GitHub.

## 3. Run migrations and start the server

```bash
python manage.py makemigrations store
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- API root: `http://127.0.0.1:8000/api/`
- Django Admin: `http://127.0.0.1:8000/admin/`
- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- ReDoc: `http://127.0.0.1:8000/api/redoc/`
- OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

Create categories and products in Django Admin before testing the store endpoints.

## 4. Authentication

### Register a customer

`POST /api/auth/register/`

```json
{
  "username": "demo_customer",
  "email": "demo@example.com",
  "password": "StrongPass123!",
  "first_name": "Demo",
  "last_name": "Customer"
}
```

### Obtain JWT tokens

`POST /api/auth/token/`

```json
{
  "username": "demo_customer",
  "password": "StrongPass123!"
}
```

Response contains `access` and `refresh` tokens. For protected endpoints, send:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Refresh access token

`POST /api/auth/token/refresh/`

```json
{
  "refresh": "YOUR_REFRESH_TOKEN"
}
```

## 5. API endpoints

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/api/auth/register/` | Public | Register customer |
| POST | `/api/auth/token/` | Public | Get JWT tokens |
| POST | `/api/auth/token/refresh/` | Public | Refresh access token |
| GET | `/api/categories/` | Public | List categories |
| GET | `/api/categories/{id}/` | Public | Category detail |
| GET | `/api/products/` | Public | List active products |
| GET | `/api/products/{slug}/` | Public | Product detail |
| POST/PUT/PATCH/DELETE | `/api/products/` | Staff | Manage products |
| GET | `/api/cart/` | Customer | View own cart |
| POST | `/api/cart/` | Customer | Add item to cart |
| PATCH | `/api/cart/items/{id}/` | Customer | Change item quantity |
| DELETE | `/api/cart/items/{id}/` | Customer | Remove cart item |
| POST | `/api/checkout/` | Customer | Create order from cart |
| GET | `/api/orders/` | Customer | List own orders |
| GET | `/api/orders/{id}/` | Customer | View own order |

Product filtering examples:

```text
GET /api/products/?search=phone
GET /api/products/?category=accessories
```

## 6. Add a product to cart

`POST /api/cart/`

```json
{
  "product_id": 1,
  "quantity": 2
}
```

## 7. Checkout

`POST /api/checkout/`

```json
{
  "full_name": "Demo Customer",
  "phone": "+91-9876543210",
  "address": "12 Example Road",
  "city": "Shimla",
  "postal_code": "171001"
}
```

Checkout checks stock, creates an order, stores item-price snapshots, reduces stock, and clears the cart inside a database transaction.

## 8. Run tests

```bash
python manage.py test
```

## Security and production checklist

Before deploying for real customers:

- Set `DEBUG=False` and use a strong, private `SECRET_KEY`.
- Configure `ALLOWED_HOSTS` and HTTPS.
- Restrict CORS to trusted frontend origins.
- Use HTTPS and secure cookie / proxy settings appropriate to your hosting platform.
- Add throttling, logging, monitoring, backups, and database connection management.
- Add payment gateway integration using a provider's server-side verification flow; never store card details.
- Review order cancellation/refund rules and stock-restocking behavior.
- Add image upload validation, product ownership/business rules, and privacy/terms pages.
- Test the full checkout flow against MySQL before launch.

## Portfolio description

**Shop API — E-Commerce Backend**

Developed a RESTful e-commerce backend using Python, Django REST Framework, and MySQL. Implemented JWT authentication, product and category management, customer carts, transactional checkout with inventory validation, order history, and interactive Swagger API documentation.

**Core skills demonstrated:** Python, Django, DRF, REST API design, JWT, MySQL, ORM, database transactions, API documentation, and testing.

## License

This project is provided as a learning and portfolio starter. Add a license file if you intend to publish or distribute it publicly.
