# Stock Portfolio Tracker

# Step 1: Define stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 350,
    "GOOGL": 140
}

total_investment = 0
portfolio = []

# Step 2: Display available stocks
print("Welcome to Stock Portfolio Tracker")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

# Step 3: Get number of stocks
n = int(input("\nHow many stocks do you own? "))
print("enter your stock name in uppercase(capital letter)")
# Step 4: Get stock details
for i in range(n):

    stock_name = input(
        "\nEnter stock name: "
    ).upper()

    if stock_name in stock_prices:

        quantity = int(input(
            "Enter quantity: "
        ))

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        portfolio.append(
            (stock_name, quantity, investment)
        )

        print("Investment Value:", investment)

    else:
        print("Stock not found!")

# Step 5: Display total investment
print("\nTotal Portfolio Value:", total_investment)

# Step 6: Save results
with open("portfolio.txt", "w") as file:

    file.write("Stock Portfolio Report\n")

    for stock, quantity, investment in portfolio:

        file.write(
            f"{stock} - Quantity: {quantity}, "
            f"Value: {investment}\n"
        )

    file.write(
        f"\nTotal Investment: {total_investment}"
    )

print("\nPortfolio saved successfully!")
