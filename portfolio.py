
import csv
import os

FILE_NAME = "stocks.csv"


def save_portfolio(portfolio):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["company", "quantity", "purchase_price", "current_price"]
        )
        writer.writeheader()
        writer.writerows(portfolio)


def load_portfolio():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", newline="") as file:
        return list(csv.DictReader(file))


def add_stock(portfolio, company, quantity, purchase_price, current_price):
    stock = {
        "company": company,
        "quantity": int(quantity),
        "purchase_price": float(purchase_price),
        "current_price": float(current_price)
    }
    portfolio.append(stock)
    save_portfolio(portfolio)
    print(f"{company} added successfully!")


def view_stocks(portfolio):
    if not portfolio:
        print("Your portfolio is empty.")
        return

    print("\n----- YOUR STOCK PORTFOLIO -----")
    for stock in portfolio:
        print(
            f"{stock['company']} | Quantity: {stock['quantity']} | "
            f"Purchase: ₹{stock['purchase_price']} | "
            f"Current: ₹{stock['current_price']}"
        )


def calculate_total_investment(portfolio):
    total = sum(
        int(s["quantity"]) * float(s["purchase_price"])
        for s in portfolio
    )
    print(f"\nTotal Investment: ₹{total:.2f}")


def calculate_profit_loss(portfolio):
    investment = sum(
        int(s["quantity"]) * float(s["purchase_price"])
        for s in portfolio
    )
    current_value = sum(
        int(s["quantity"]) * float(s["current_price"])
        for s in portfolio
    )

    profit_loss = current_value - investment

    print(f"Current Portfolio Value: ₹{current_value:.2f}")
    print(f"Profit/Loss: ₹{profit_loss:.2f}")


def delete_stock(portfolio, company):
    for stock in portfolio:
        if stock["company"].lower() == company.lower():
            portfolio.remove(stock)
            save_portfolio(portfolio)
            print(f"{company} deleted successfully!")
            return

    print("Company not found.")


def update_stock(portfolio, company, quantity, purchase_price, current_price):
    for stock in portfolio:
        if stock["company"].lower() == company.lower():
            stock["quantity"] = int(quantity)
            stock["purchase_price"] = float(purchase_price)
            stock["current_price"] = float(current_price)
            save_portfolio(portfolio)
            print(f"{company} updated successfully!")
            return

    print("Company not found.")
