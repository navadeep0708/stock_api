def analyze_stock(data):

    closes = [d["close"] for d in data]

    avg_price = sum(closes) / len(closes)
    highest = max(closes)
    lowest = min(closes)

    trend = "Bullish" if closes[-1] > closes[0] else "Bearish"

    return {
        "average_price": avg_price,
        "highest_price": highest,
        "lowest_price": lowest,
        "trend": trend
    }