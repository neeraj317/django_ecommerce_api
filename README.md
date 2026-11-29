# Django E-Commerce REST API

A backend E-Commerce REST API built using **Python, Django, Django REST Framework and PostgreSQL**, with JWT Authentication and Swagger API Documentation.

## 🚀 Project Overview

This project provides RESTful APIs for an E-Commerce application. It includes user authentication, product and category management, shopping cart functionality, checkout and order management.

## 🛠️ Tech Stack

- Python
- Django 5.2
- Django REST Framework
- PostgreSQL
- JWT Authentication (Simple JWT)
- drf-spectacular
- Swagger UI
- Redoc

## ✨ Features

- User Registration
- JWT Authentication
- JWT Token Refresh
- Category Management
- Product Management
- Shopping Cart Management
- Add and Update Cart Items
- Remove Cart Items
- Checkout API
- Order Management
- API Documentation with Swagger and Redoc

## 📁 Project Structure

```text
django_ecommerce_api/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── store/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py
│   └── tests.py
│
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/neeraj317/django_ecommerce_api.git
```

### 2. Open Project Folder

```bash
cd django_ecommerce_api
```

If `manage.py` is inside the inner project folder, navigate into that folder:

```bash
cd django_ecommerce_api
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create your `.env` file using `.env.example`.

Configure your database credentials:

```env
DB_ENGINE=postgresql
DB_NAME=ecommerce_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Also configure the Django secret key and other required environment settings from your project configuration.

### 7. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Start Development Server

```bash
python manage.py runserver
```

Server URL:

http://127.0.0.1:8000/

## 📚 API Documentation

Swagger UI:

http://127.0.0.1:8000/api/docs/

Redoc:

http://127.0.0.1:8000/api/redoc/

OpenAPI Schema:

http://127.0.0.1:8000/api/schema/

## 🔑 Authentication Endpoints

| Method | Endpoint |
|---|---|
| POST | `/api/auth/token/` |
| POST | `/api/auth/token/refresh/` |

## 🛍️ Main API Modules

| Module | Functionality |
|---|---|
| Authentication | Register and JWT login |
| Categories | Category listing and details |
| Products | Product management |
| Cart | Shopping cart operations |
| Checkout | Order checkout |
| Orders | Order management |

## 🔒 Security

- JWT-based authentication
- Django permission classes
- Environment-based configuration
- Protected API endpoints

## 👨‍💻 Author

**Neeraj**

GitHub: https://github.com/neeraj317

## 📌 Project Status

Development project – E-Commerce REST API.

---

⭐ If you find this project useful, consider giving it a star on GitHub!
