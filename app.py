from flask import Flask, request, jsonify, render_template
from services.stock_service import (
    get_company_info,
    get_stock_data,
    get_historical_data
)
from utils.analysis import analyze_stock

app = Flask(__name__)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Company Info
@app.route("/company/<symbol>")
def company(symbol):
    return jsonify(get_company_info(symbol))


# Stock Data
@app.route("/stock/<symbol>")
def stock(symbol):
    return jsonify(get_stock_data(symbol))


# Historical
@app.route("/historical/<symbol>")
def historical(symbol):

    data = get_historical_data(symbol,"2024-01-01","2024-01-10")

    return jsonify(data)


# Analysis
@app.route("/analysis/<symbol>")
def analysis(symbol):

    historical = get_historical_data(symbol,"2024-01-01","2024-01-10")

    return jsonify(analyze_stock(historical))


if __name__ == "__main__":
    app.run(debug=True)