# Portfolio Tracker Backend API

A backend service built with FastAPI that allows users to track their stock portfolios, fetch live market prices, and calculate portfolio value and profit/loss.

The API provides endpoints for user authentication, adding stocks to a portfolio, and retrieving portfolio statistics. It integrates with external market data to compute real-time portfolio performance.

---

## Features

* User registration and login
* Secure password hashing
* JWT-based authentication
* Add stocks to a portfolio
* Fetch live stock prices using Yahoo Finance
* Portfolio value calculation
* Profit and loss (PnL) computation
* SQLite database integration
* REST API endpoints
* Interactive API documentation

---

## Project Structure

portfolio-tracker-api
│
├── app
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── services.py
│   └── dependencies.py
│
├── requirements.txt
├── .env
└── README.md

---

## Technologies Used

Python
FastAPI
SQLAlchemy
SQLite
Pydantic
JWT Authentication
yfinance API

---

## Installation

Clone the repository:

git clone https://github.com/RajveerBuilds/portfolio-tracker-api.git

Move into the project directory:

cd portfolio-tracker-api

Install dependencies:

pip install -r requirements.txt

---

## Running the Server

Start the API server:

uvicorn app.main:app --reload

Server will run at:

http://127.0.0.1:8000

---

## API Documentation

FastAPI automatically generates interactive API documentation.

Open:

http://127.0.0.1:8000/docs

You can test all endpoints directly from the browser.

---

## Example API Workflow

### Register User

POST /auth/register

{
"username": "rajveer",
"password": "1234"
}

---

### Login

POST /auth/login

Returns a JWT authentication token.

---

### Add Stock to Portfolio

POST /portfolio/add-stock/{user_id}

{
"symbol": "AAPL",
"quantity": 5,
"buy_price": 170
}

---

### Get Portfolio Value

GET /portfolio/value/{user_id}

Example Response:

{
"portfolio": [
{
"symbol": "AAPL",
"quantity": 5,
"buy_price": 170,
"current_price": 250,
"value": 1250,
"pnl": 400
}
],
"total_value": 1250,
"total_cost": 850,
"total_pnl": 400
}

---

## Concepts Demonstrated

* Backend API development
* REST architecture
* Database modeling
* Authentication and security
* Financial data processing
* Integration with external APIs

---

## Author

Rajveer Jaiswal