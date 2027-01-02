# Django E-Commerce API

A Django-based E-Commerce API project built using Python, Django REST Framework and modern backend technologies.

## 🌐 Live Demo

**Live Project:** https://djangoecommerceapi-production.up.railway.app

## 🚀 Technologies Used

- Python
- Django 5.x
- Django REST Framework
- JWT Authentication
- PostgreSQL
- MySQL
- Gunicorn
- WhiteNoise
- Pillow

## ✨ Project Overview

This project provides a backend foundation for an E-Commerce application using Django REST Framework.

Features include:
- REST API development
- Authentication support
- Database connectivity
- API documentation
- Production deployment support

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/neeraj317/django_ecommerce_api.git
cd django_ecommerce_api
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file and configure:

- SECRET_KEY
- DEBUG
- ALLOWED_HOSTS
- Database credentials

### 6. Run Migrations

```bash
python manage.py migrate
```

### 7. Start Server

```bash
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## 🚀 Deployment

Hosted on Render.

Build Command:

```bash
pip install -r requirements.txt
```

Start Command:

```bash
gunicorn config.wsgi:application
```

## 🔐 Security

- Keep SECRET_KEY private.
- Set DEBUG=False in production.
- Configure ALLOWED_HOSTS.
- Never upload `.env` files to GitHub.

## 👨‍💻 Author

**Neeraj**

GitHub: https://github.com/neeraj317

## 📜 License

Available for learning and development purposes.
