print("===================================")
print("      STOCK PORTFOLIO TRACKER")
print("===================================")

# Predefined stock prices
stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "RELIANCE": 2800,
    "WIPRO": 450,
    "HDFC": 1700
}

portfolio = {}
total_investment = 0

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, "- Rs.", price)

print("\nEnter your stock details.")

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available. Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        investment = stock_prices[stock] * quantity

        portfolio[stock] = portfolio.get(stock, 0) + quantity
        total_investment += investment

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid number.")

print("\n========== PORTFOLIO SUMMARY ==========")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(stock, "| Quantity:", quantity, "| Value: Rs.", value)

print("---------------------------------------")
print("Total Investment: Rs.", total_investment)
print("Thank you for using Stock Portfolio Tracker!")