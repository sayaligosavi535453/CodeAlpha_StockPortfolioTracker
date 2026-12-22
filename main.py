
from portfolio import (
    add_stock,
    view_stocks,
    calculate_total_investment,
    calculate_profit_loss,
    delete_stock,
    update_stock,
    load_portfolio
)

portfolio = load_portfolio()

while True:
    print("\n===== STOCK PORTFOLIO TRACKER PRO =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Calculate Total Investment")
    print("4. Calculate Profit/Loss")
    print("5. Update Stock")
    print("6. Delete Stock")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        company = input("Company name: ")
        quantity = int(input("Quantity: "))
        purchase_price = float(input("Purchase price: "))
        current_price = float(input("Current price (sample): "))

        add_stock(portfolio, company, quantity, purchase_price, current_price)

    elif choice == "2":
        view_stocks(portfolio)

    elif choice == "3":
        calculate_total_investment(portfolio)

    elif choice == "4":
        calculate_profit_loss(portfolio)

    elif choice == "5":
        company = input("Company to update: ")
        quantity = int(input("New quantity: "))
        purchase_price = float(input("New purchase price: "))
        current_price = float(input("New current price: "))

        update_stock(portfolio, company, quantity, purchase_price, current_price)

    elif choice == "6":
        company = input("Company to delete: ")
        delete_stock(portfolio, company)

    elif choice == "7":
        print("Thank you for using Stock Portfolio Tracker Pro!")
        break

    else:
        print("Invalid choice. Please try again.")

