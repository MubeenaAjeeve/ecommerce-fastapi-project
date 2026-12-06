# E-Commerce Management System — Mini Project Report

## 1. Introduction
The E-Commerce Management System is a RESTful backend application developed using FastAPI and PostgreSQL. It models the main operations of an online retail store, allowing customers to register, browse products, maintain a shopping cart and place orders. Administrators manage categories and products.

## 2. Objectives
- Build REST APIs using FastAPI.
- Store application data persistently in PostgreSQL.
- Implement secure user authentication using JWT.
- Apply role-based authorization for administrator operations.
- Manage products, categories, shopping carts and customer orders.
- Follow HTTP methods and status codes appropriate to each operation.

## 3. Modules
1. Authentication: customer registration, login, password hashing and JWT.
2. User: retrieve the authenticated user's profile.
3. Category: list categories and administrator category creation.
4. Product: list, search, filter, view, create, update and deactivate products.
5. Cart: add products, view cart, update quantity and remove items.
6. Order: checkout, stock deduction and order history.

## 4. Database Design
The database contains six tables: users, categories, products, cart_items, orders and order_items. A user can have multiple cart items and orders. A category can contain multiple products. An order contains one or more order items. Foreign keys maintain relationships between records.

## 5. Authentication and Authorization
Passwords are stored as secure password hashes and are never stored in plain text. Login returns a signed JWT access token. Protected endpoints require a valid bearer token. Product and category creation or product updates are restricted to users whose role is administrator.

## 6. API Design
The application uses resource-oriented endpoints and standard HTTP methods: GET to retrieve, POST to create, PATCH to partially update and DELETE to deactivate/remove. It returns meaningful HTTP status codes such as 200, 201, 204, 400, 401, 403, 404 and 409.

## 7. Tools and Technologies
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Pydantic
- JWT
- Swagger UI

## 8. How to Run
Create a PostgreSQL database named ecommerce_db, configure the `.env` file, install packages from requirements.txt and run `uvicorn app.main:app --reload`. API documentation is available at `/docs`.

## 9. Conclusion
The project demonstrates how a real-world e-commerce backend can be structured with REST APIs, relational database persistence, authentication, authorization and business workflows for shopping carts and orders.
