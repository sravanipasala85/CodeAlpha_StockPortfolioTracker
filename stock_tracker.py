# Task 2: Stock Portfolio Tracker
# Calculates total investment using hardcoded stock prices.

# Hardcoded stock prices (USD per share)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145,
}


def get_portfolio():
    """Ask the user for stock names and quantities."""
    portfolio = {}
    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Type 'done' when you have finished adding stocks.\n")

    while True:
        name = input("Enter stock name: ").strip().upper()

        if name == "DONE":
            break

        if name not in stock_prices:
            print("Stock not found. Please choose from the available stocks.\n")
            continue

        try:
            quantity = int(input(f"Enter quantity of {name}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.\n")
                continue
        except ValueError:
            print("Invalid quantity. Please enter a whole number.\n")
            continue

        # Add to existing quantity if the stock was already entered
        portfolio[name] = portfolio.get(name, 0) + quantity
        print(f"Added {quantity} share(s) of {name}.\n")

    return portfolio


def calculate_total(portfolio):
    """Return the total investment value and a list of result lines."""
    total = 0
    lines = []

    for name, quantity in portfolio.items():
        price = stock_prices[name]
        value = price * quantity
        total += value
        lines.append(f"{name}: {quantity} x ${price} = ${value}")

    return total, lines


def save_to_file(lines, total):
    """Save the result to a .txt file."""
    with open("portfolio_result.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("-----------------------\n")
        for line in lines:
            file.write(line + "\n")
        file.write("-----------------------\n")
        file.write(f"Total Investment: ${total}\n")
    print("Result saved to portfolio_result.txt")


def main():
    print("=== Stock Portfolio Tracker ===\n")
    portfolio = get_portfolio()

    if not portfolio:
        print("No stocks entered.")
        return

    total, lines = calculate_total(portfolio)

    print("\n--- Portfolio Summary ---")
    for line in lines:
        print(line)
    print(f"Total Investment: ${total}")

    choice = input("\nSave result to a file? (y/n): ").strip().lower()
    if choice == "y":
        save_to_file(lines, total)


if __name__ == "__main__":
    main()