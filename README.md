 Movie Ticket Booking System API

A comprehensive Django REST API for booking movie tickets with JWT authentication and Swagger documentation.

## Project Overview

This project demonstrates:
- Django models and database relationships
- Django REST Framework for building APIs
- JWT token-based authentication
- Input validation and error handling
- API documentation with Swagger
- Unit testing of core functionality

## Technology Stack

- Python 3.10+  
- Django 4.2+  
- Django REST Framework 3.14+  
- djangorestframework-simplejwt (JWT tokens)  
- drf-yasg (Swagger documentation)  
- SQLite (default database)

## Project Structure

movietix-backend/
├── movietix/ # Project settings
│ ├── settings.py # Configuration
│ ├── urls.py # Main routes
│ └── wsgi.py # Server entry point
├── bookings/ # Main app
│ ├── models.py # Database models (Movie, Show, Booking)
│ ├── serializers.py # JSON converters
│ ├── views.py # API logic
│ ├── urls.py # App routes
│ ├── validators.py # Custom validation functions
│ ├── exceptions.py # Error handling
│ └── tests.py # Unit tests
├── manage.py # Django command runner
└── requirements.txt # Python dependencies

## Quick Start Guide

### Step 1: Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
# source venv/bin/activate

# Install required packages
pip install -r requirements.txt

# Create database tables
python manage.py makemigrations
python manage.py migrate

# Create database tables
python manage.py makemigrations
python manage.py migrate


---


