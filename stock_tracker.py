import csv
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}
portfolio = []
total_investment = 0
print("===== AVAILABLE STOCKS =====")
for symbol, price in stocks.items():
    print(f"{symbol} : ${price}")
print("\n===== STOCK PORTFOLIO TRACKER =====")
while True:
    try:
        number_of_stocks = int(input("\nHow many different stocks do you want to add? "))
        if number_of_stocks > 0:
            break
        else:
            print("Please enter a positive number.")
    except ValueError:
        print("Invalid input! Please enter a whole number.")
for i in range(number_of_stocks):
    print(f"\nEnter details for stock {i + 1}")
    while True:
        symbol = input("Enter stock symbol: ").strip().upper()
        if symbol in stocks:
            break
        else:
            print("Invalid stock symbol! Please choose from the available stocks.")
    while True:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                break
            else:
                print("Quantity must be greater than zero.")
        except ValueError:
            print("Invalid quantity! Please enter a whole number.")
    investment = stocks[symbol] * quantity
    portfolio.append({
        "symbol": symbol,
        "quantity": quantity,
        "price": stocks[symbol],
        "investment": investment
    })
    total_investment += investment
print("\n===== YOUR STOCK PORTFOLIO =====")
for stock in portfolio:
    print(
        f"{stock['symbol']} | "
        f"Quantity: {stock['quantity']} | "
        f"Price: ${stock['price']} | "
        f"Investment: ${stock['investment']}"
    )
print("\nTotal Portfolio Investment: $", total_investment)
with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Stock", "Quantity", "Price", "Investment"])
    for stock in portfolio:
        writer.writerow([
            stock["symbol"],
            stock["quantity"],
            stock["price"],
            stock["investment"]
        ])
    writer.writerow(["TOTAL", "", "", total_investment])
print("\nPortfolio successfully saved to portfolio.csv!")