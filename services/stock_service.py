import yfinance as yf


def get_company_info(symbol):
    stock = yf.Ticker(symbol)
    info = stock.info

    return {
        "company_name": info.get("longName"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "summary": info.get("longBusinessSummary")
    }


def get_stock_data(symbol):
    stock = yf.Ticker(symbol)
    info = stock.info

    return {
        "symbol": symbol,
        "current_price": info.get("currentPrice"),
        "day_high": info.get("dayHigh"),
        "day_low": info.get("dayLow"),
        "price_change": info.get("regularMarketChange"),
        "percent_change": info.get("regularMarketChangePercent"),
        "market_state": info.get("marketState")
    }


def get_historical_data(symbol, start, end):
    stock = yf.Ticker(symbol)
    hist = stock.history(start=start, end=end)

    data = []

    for date, row in hist.iterrows():
        data.append({
            "date": str(date.date()),
            "open": row["Open"],
            "close": row["Close"],
            "high": row["High"],
            "low": row["Low"],
            "volume": int(row["Volume"])
        })

    return data