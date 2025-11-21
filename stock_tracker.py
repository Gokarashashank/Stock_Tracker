# Simple Stock Tracker

# Step 1: Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135
}

# Step 2: Initialize dictionary for user holdings
user_stocks = {}

print("Welcome to Simple Stock Tracker!\n")
print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Step 3: Take user input
while True:
    stock_name = input("\nEnter stock symbol (or 'done' to finish): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("❌ Invalid stock symbol. Try again.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        if quantity <= 0:
            print("Quantity must be positive.")
            continue
        user_stocks[stock_name] = quantity
    except ValueError:
        print("Invalid quantity. Please enter a number.")

# Step 4: Calculate total investment
total_value = 0
print("\nYour Stock Summary:")
for stock, qty in user_stocks.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock}: {qty} × ${price} = ${value}")

print(f"\n💰 Total Investment Value: ${total_value}")

# Step 5: Option to save results
save_choice = input("\nWould you like to save your result? (yes/no): ").lower()

if save_choice == "yes":
    file_type = input("Save as (txt/csv): ").lower()
    
    if file_type == "txt":
        with open("stock_summary.txt", "w") as f:
            f.write("Stock Summary\n")
            for stock, qty in user_stocks.items():
                f.write(f"{stock}: {qty} × ${stock_prices[stock]} = ${stock_prices[stock] * qty}\n")
            f.write(f"\nTotal Investment: ${total_value}")
        print("✅ Results saved to stock_summary.txt")
    
    elif file_type == "csv":
        import csv
        with open("stock_summary.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for stock, qty in user_stocks.items():
                writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock] * qty])
            writer.writerow([])
            writer.writerow(["Total", "", "", total_value])
        print("✅ Results saved to stock_summary.csv")
    
    else:
        print("Invalid file type. Skipping save.")
