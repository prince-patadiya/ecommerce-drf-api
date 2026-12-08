# E-Commerce Backend API 🛒

> **⏳ Live Deployment Note:** This API is hosted on Render's free tier. Please allow **40-50 seconds** for the server to wake up from sleep mode upon your first request.

## 📌 Overview
A robust and scalable RESTful API for an E-commerce platform, built with Python, Django REST Framework, and MySQL. This project focuses on database optimization, secure user authentication, and strict concurrency control during the checkout process.

## 🚀 Core Features & Logic
* **Stateless Authentication:** Implemented `Simple JWT` (Access & Refresh tokens) for secure, session-less API authentication.
* **Concurrency Control (Safe Checkout):** Engineered order placement logic using `transaction.atomic` and `select_for_update` to prevent race conditions and ensure accurate stock deduction during concurrent checkouts.
* **ORM Optimization:** Resolved N+1 query bottlenecks using `select_related` (for Foreign Keys) and `prefetch_related` (for Reverse Relations), significantly reducing database hits.
* **Role-Based Access:** Configured custom permissions (e.g., `IsAdminOrReadOnly`) to restrict product creation, updates, and deletions to admin users only.
* **CORS Configured:** Securely configured Cross-Origin Resource Sharing (CORS) to allow safe frontend integration.

## 🛠️ Tech Stack
* **Backend:** Python (Core & OOPs), Django, Django REST Framework (DRF)
* **Database:** MySQL
* **Security:** JWT Authentication, CORS Headers
* **Deployment & Tools:** Render, Git, GitHub, Postman

## 🔗 Key API Endpoints
* `POST /api/token/` - Obtain JWT Access and Refresh tokens.
* `GET /api/products/` - List all available products.
* `POST /api/orders/` - Place a new order (Protected route, handles stock deduction).

## ⚙️ Local Setup
1. Clone the repository: `git clone <your-repo-link>`
2. Create a virtual environment and install dependencies: `pip install -r requirements.txt`
3. Configure your `.env` file with MySQL credentials and `SECRET_KEY`.
4. Run migrations: `python manage.py migrate`
5. Start the server: `python manage.py runserver`
