stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "HDFC": 1600,
    "RELIANCE": 2800,
    "WIPRO": 500
}

total_portfolio = 0

print("Welcome to Stock Portfolio Tracker")
print("Available Stocks: TCS, INFOSYS, HDFC, RELIANCE, WIPRO")

number_of_stocks = int(input("How many stocks do you want to add? "))

for i in range(number_of_stocks):
    print("\nStock", i + 1)

    stock = input("Enter Stock Name: ").upper()
    quantity = int(input("Enter Quantity: "))

    if stock in stock_prices:
        price = stock_prices[stock]
        total = price * quantity
        total_portfolio = total_portfolio + total

        print(stock, "Price:", price)
        print(stock, "Total Value:", total)
    else:
        print("Stock not found. Please enter a valid stock name.")

print("\nFinal Portfolio Value:", total_portfolio)