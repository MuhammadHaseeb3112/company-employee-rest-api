# Company Employee REST API

A comprehensive Django REST Framework learning project demonstrating multiple API development approaches, authentication methods, pagination, and API documentation.

## Features

* Function Based Views (FBV)
* Class Based Views (APIView)
* ViewSets & Routers
* Model Serializers
* Nested Serializers
* CRUD Operations
* JWT Authentication
* Custom User Registration
* Custom Login API
* Logout API
* Token Authentication (Learning Purpose)
* Pagination
* Swagger Documentation
* OpenAPI Schema Generation
* Company ↔ Employee Relationships
* Person ↔ Job Relationships

---

# Tech Stack

* Python 3.13
* Django
* Django REST Framework
* Simple JWT
* DRF Spectacular (Swagger/OpenAPI)
* SQLite

---

# Project Structure

companyapi/
│
├── companyapp/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── personapi/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
└── requirements.txt

---

# Installation

Clone the repository

```bash
git clone https://github.com/MuhammadHaseeb3112/company-employee-rest-api.git
```

Move into the project directory

```bash
cd company-employee-rest-api
```

Create virtual environment

```bash
python -m venv env
```

Activate virtual environment

Windows

```bash
env\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Create superuser

```bash
python manage.py createsuperuser
```

Run development server

```bash
python manage.py runserver
```

---

# Authentication

## Register User

POST

```http
/api/pc/register/
```

Request

```json
{
    "username": "haseeb",
    "email": "haseeb@example.com",
    "password": "password123"
}
```

---

## Custom Login API

POST

```http
/api/pc/login/
```

Request

```json
{
    "username": "haseeb",
    "password": "password123"
}
```

Response

```json
{
    "message": "Login successful",
    "token": "token_value",
    "username": "haseeb"
}
```

---

## Logout

POST

```http
/api/pc/logout/
```

---

# JWT Authentication

## Obtain Access & Refresh Tokens

POST

```http
/api/token/
```

Request

```json
{
    "username": "haseeb",
    "password": "password123"
}
```

Response

```json
{
    "refresh": "refresh_token",
    "access": "access_token"
}
```

---

## Refresh Access Token

POST

```http
/api/token/refresh/
```

Request

```json
{
    "refresh": "refresh_token"
}
```

---

# Swagger Documentation

Swagger UI

```http
/api/docs/
```

OpenAPI Schema

```http
/api/schema/
```

---

# Company API Endpoints

## List Companies

GET

```http
/api/companies/
```

## Create Company

POST

```http
/api/companies/
```

## Retrieve Company

GET

```http
/api/companies/{id}/
```

## Update Company

PUT

```http
/api/companies/{id}/
```

## Partial Update Company

PATCH

```http
/api/companies/{id}/
```

## Delete Company

DELETE

```http
/api/companies/{id}/
```

## Company Employees

GET

```http
/api/companies/{id}/employees/
```

---

# Employee API Endpoints

## List Employees

GET

```http
/api/employees/
```

## Create Employee

POST

```http
/api/employees/
```

## Retrieve Employee

GET

```http
/api/employees/{id}/
```

## Update Employee

PUT

```http
/api/employees/{id}/
```

## Partial Update Employee

PATCH

```http
/api/employees/{id}/
```

## Delete Employee

DELETE

```http
/api/employees/{id}/
```

---

# Person API (ViewSet)

## List Persons

GET

```http
/api/pc/person/
```

## Create Person

POST

```http
/api/pc/person/
```

## Retrieve Person

GET

```http
/api/pc/person/{id}/
```

## Update Person

PUT

```http
/api/pc/person/{id}/
```

## Partial Update Person

PATCH

```http
/api/pc/person/{id}/
```

## Delete Person

DELETE

```http
/api/pc/person/{id}/
```

---

# Job API (ViewSet)

## List Jobs

GET

```http
/api/pc/job/
```

## Create Job

POST

```http
/api/pc/job/
```

## Retrieve Job

GET

```http
/api/pc/job/{id}/
```

## Update Job

PUT

```http
/api/pc/job/{id}/
```

## Partial Update Job

PATCH

```http
/api/pc/job/{id}/
```

## Delete Job

DELETE

```http
/api/pc/job/{id}/
```

---

# APIView Demonstration Endpoints

Person APIView

```http
/api/pc/personss/
```

Job APIView

```http
/api/pc/jobss/
```

Supported Methods

* GET
* POST
* PUT
* PATCH
* DELETE

---

# Function Based View Demonstration Endpoints

Person FBV

```http
/api/pc/persons/
```

Job FBV

```http
/api/pc/jobs/
```

Supported Methods

* GET
* POST
* PUT
* PATCH
* DELETE

---

# Learning Concepts Covered

This project demonstrates:

* Django Models
* Relationships
* Foreign Keys
* Serializers
* Nested Serializers
* Function Based Views
* APIViews
* ViewSets
* Routers
* Pagination
* Authentication
* JWT Authentication
* Swagger Documentation
* CRUD Operations
* REST API Design
* API Testing with Postman

---

# Future Improvements

* Filtering
* Searching
* Ordering
* Custom Permissions
* Throttling
* Redis Caching
* Celery
* Docker
* FastAPI Integration
* Kafka Integration
* Microservices Architecture

---

# Author

Muhammad Haseeb

GitHub:
https://github.com/MuhammadHaseeb3112
