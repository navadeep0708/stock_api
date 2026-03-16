# Flask Stock Market API

## Description

This project is a Flask-based API that retrieves company information, stock market data, historical stock data, and provides analytical insights using the Yahoo Finance API.

## Technologies Used

- Python
- Flask
- yfinance
- pandas

## Installation

1. Clone or download the project
2. Install dependencies

pip install -r requirements.txt

3. Run the server

python app.py

Server runs at:
http://127.0.0.1:5000

## API Endpoints

# 1. Company Information

GET /company/<symbol>

Example:
http://127.0.0.1:5000/company/AAPL

# 2. Stock Market Data

GET /stock/<symbol>

Example:
http://127.0.0.1:5000/stock/AAPL

# 3. Historical Data

POST /historical

Body JSON:
{
"symbol": "AAPL",
"start_date": "2024-01-01",
"end_date": "2024-01-10"
}

### 4. Analytical Insights

POST /analysis

Body JSON:
{
"symbol": "AAPL",
"start_date": "2024-01-01",
"end_date": "2024-02-01"
}
