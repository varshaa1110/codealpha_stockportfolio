# 📊 Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 135,
    "MSFT": 310,
    "AMZN": 140
}

portfolio = {}  # to store user stocks and quantities

print("📊 Welcome to the Stock Portfolio Tracker 📊")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()
    
    if stock == "DONE":
        break
    elif stock not in stock_prices:
        print("⚠️ Invalid stock symbol. Try again!")
        continue
    
    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        if stock in portfolio:
            portfolio[stock] += quantity
        else:
            portfolio[stock] = quantity
    except ValueError:
        print("⚠️ Quantity must be a number. Try again!")

# --- Calculation ---
if portfolio:
    print("\n📈 Your Portfolio Summary 📈")
    total_investment = 0
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        total_investment += value
        print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")
    
    print(f"\n💰 Total Investment Value: ${total_investment}")

    # Save to file (optional)
    with open("portfolio.txt", "w") as f:
        f.write("Your Portfolio Summary\n")
        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}\n")
        f.write(f"\nTotal Investment Value: ${total_investment}")
    print("✅ Portfolio saved to portfolio.txt")
else:
    print("\nNo stocks entered. Portfolio is empty!")

