import yfinance as yf


def get_price_movements(symbols: list[str]) -> list[dict]:
    movements = []

    for symbol in symbols:
        history = yf.Ticker(symbol).history(period="5d")
        if len(history) < 2:
            continue

        previous_close = float(history["Close"].iloc[-2])
        latest_close = float(history["Close"].iloc[-1])
        change_percent = ((latest_close - previous_close) / previous_close) * 100

        movements.append(
            {
                "symbol": symbol,
                "previous_close": previous_close,
                "latest_close": latest_close,
                "change_percent": change_percent,
            }
        )

    return sorted(movements, key=lambda item: abs(item["change_percent"]), reverse=True)

