import yfinance as yf

def get_stock_price(symbol):

    data = yf.Ticker(symbol)

    price = data.history(period="1d")["Close"].iloc[-1]

    return float(price)


def calculate_portfolio(stocks):

    portfolio = []

    total_value = 0
    total_cost = 0

    for s in stocks:

        current_price = get_stock_price(s.symbol)

        value = current_price * s.quantity
        cost = s.buy_price * s.quantity

        pnl = value - cost

        portfolio.append({
            "symbol": s.symbol,
            "quantity": s.quantity,
            "buy_price": s.buy_price,
            "current_price": current_price,
            "value": value,
            "pnl": pnl
        })

        total_value += value
        total_cost += cost

    return {
        "portfolio": portfolio,
        "total_value": total_value,
        "total_cost": total_cost,
        "total_pnl": total_value - total_cost
    }