# E-Commerce Management API

A student mini-project implementing a real-world online retail backend using **FastAPI** and **PostgreSQL**.

## Features
- Customer registration and login using JWT bearer tokens
- Secure password hashing
- Role-based access: customer and administrator
- Product categories and product catalogue
- Product search, category filter and pagination
- Shopping cart: add, view, update and remove items
- Checkout, stock deduction and order history
- Automatic interactive API documentation with Swagger UI

## Technology
Python 3.10+, FastAPI, SQLAlchemy 2, PostgreSQL, Pydantic v2, JWT.

## 1. Create the PostgreSQL database
Open pgAdmin or the PostgreSQL terminal and run:

```sql
CREATE DATABASE ecommerce_db;
```

## 2. Set up the project
Open a terminal in this project folder:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and edit `DATABASE_URL` with your PostgreSQL username and password. Change `SECRET_KEY` to a long random value.

Example:
```env
DATABASE_URL=postgresql+psycopg2://postgres:YourPassword@localhost:5432/ecommerce_db
SECRET_KEY=use-a-long-random-secret-here
```

## 3. Run the API

```bash
uvicorn app.main:app --reload
```

Open:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Health check: http://127.0.0.1:8000/health

Tables are created automatically the first time the application starts.

## 4. Suggested testing sequence in Swagger UI

1. `POST /api/auth/register` — register a customer.
2. `POST /api/auth/login` — enter the registered email in the `username` field and the password. Copy the access token.
3. Click **Authorize** and paste the token (or `Bearer <token>` if prompted).
4. Create an administrator using the SQL instructions below, then log in again as that account.
5. As administrator, create a category using `POST /api/categories`.
6. As administrator, create a product using `POST /api/products`.
7. As customer, list products, add one to cart, view cart and checkout.
8. View the order using `GET /api/orders`.

## 5. Create an administrator account
First register a normal account using `/api/auth/register`. Then run this SQL in pgAdmin:

```sql
UPDATE users SET role = 'admin' WHERE email = 'admin@example.com';
```

Replace the email with the registered account's email. Log in again after changing the role. Never expose admin registration publicly.

## Main API endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/` | Public | Welcome message |
| GET | `/health` | Public | Health check |
| POST | `/api/auth/register` | Public | Register customer |
| POST | `/api/auth/login` | Public | Login and get JWT |
| GET | `/api/auth/me` | Authenticated | Current user profile |
| GET | `/api/categories` | Public | List categories |
| POST | `/api/categories` | Admin | Create category |
| GET | `/api/products` | Public | List/search/filter products |
| GET | `/api/products/{id}` | Public | Product details |
| POST | `/api/products` | Admin | Create product |
| PATCH | `/api/products/{id}` | Admin | Update product |
| DELETE | `/api/products/{id}` | Admin | Soft-delete product |
| GET | `/api/cart` | Authenticated | View own cart |
| POST | `/api/cart/items` | Authenticated | Add item |
| PATCH | `/api/cart/items/{id}` | Authenticated | Change quantity |
| DELETE | `/api/cart/items/{id}` | Authenticated | Remove item |
| POST | `/api/orders/checkout` | Authenticated | Place order |
| GET | `/api/orders` | Authenticated | View own orders |
| GET | `/api/orders/{id}` | Authenticated | View own order |

## Example request bodies

Register:
```json
{
  "name": "Asha",
  "email": "asha@example.com",
  "password": "Password@123"
}
```

Create category (admin):
```json
{
  "name": "Electronics",
  "description": "Electronic devices and accessories"
}
```

Create product (admin):
```json
{
  "name": "Wireless Mouse",
  "description": "Rechargeable wireless mouse",
  "price": 799.00,
  "stock": 20,
  "category_id": 1
}
```

Add to cart:
```json
{
  "product_id": 1,
  "quantity": 2
}
```

## Database tables
- `users` — account details, password hash and role
- `categories` — product categories
- `products` — product details, price and available stock
- `cart_items` — each customer's cart
- `orders` — order header and total
- `order_items` — product snapshot, unit price and quantity for each order

## Notes for submission
- Do not upload your real `.env` file or database password to GitHub/LMS.
- Include this README and the source code in your submission.
- Run and test the endpoints on your own computer before final submission.
- This is an educational project. For production, add database migrations, stricter CORS settings, automated tests, payment integration and deployment configuration.
