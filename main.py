import json
import requests
from datetime import datetime

CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")


class Transaction:
    def __init__(self, amount, category, transaction_type, date):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date


class BudgetManager:
    def __init__(self):
        self.transactions = []
        self.used_categories = set()

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.used_categories.add(transaction.category)

    def save_transactions(self):
        data = []

        for transaction in self.transactions:
            transaction_data = {
                "amount": transaction.amount,
                "category": transaction.category,
                "transaction_type": transaction.transaction_type,
                "date": transaction.date
            }

            data.append(transaction_data)

        with open("transactions.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_transactions(self):
        try:
            with open("transactions.json", "r") as file:
                data = json.load(file)

            for item in data:
                transaction = Transaction(
                    item["amount"],
                    item["category"],
                    item["transaction_type"],
                    item["date"]
                )

                self.add_transaction(transaction)

        except FileNotFoundError:
            print("No previous transactions found.")

        except json.JSONDecodeError:
            print("Error: Transaction file contains invalid data.")

    def calculate_income(self):
        total = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                total += transaction.amount

        return total

    def calculate_expenses(self):
        total = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "expense":
                total += transaction.amount

        return total

    def calculate_balance(self):
        return self.calculate_income() - self.calculate_expenses()


def add_transaction(manager):
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount > 0:
                break
            else:
                print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    while True:
        category = input("Enter category: ").strip().title()

        if category in CATEGORIES:
            break
        else:
            print("Invalid category. Please choose from:", CATEGORIES)

    while True:
        transaction_type = input("Enter type (income/expense): ").lower()

        if transaction_type == "income" or transaction_type == "expense":
            break
        else:
            print("Invalid type. Please enter income or expense.")

    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")

    transaction = Transaction(amount, category, transaction_type, date)
    manager.add_transaction(transaction)
    manager.save_transactions()

    print("Transaction saved successfully!")


def view_transactions(manager):
    if len(manager.transactions) == 0:
        print("No transactions found.")

    else:
        for transaction in manager.transactions:
            print("\nAmount:", transaction.amount)
            print("Category:", transaction.category)
            print("Type:", transaction.transaction_type)
            print("Date:", transaction.date)


def convert_currency(manager):
    try:
        amount = manager.calculate_balance()

        currency = input(
            "Enter target currency (e.g. NPR, EUR, GBP): "
        ).strip().upper()

        url = "https://open.er-api.com/v6/latest/USD"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        rates = data["rates"]

        if currency in rates:
            converted_amount = amount * rates[currency]

            print("Your balance:", round(amount, 2), "USD")
            print(
                "Converted balance:",
                round(converted_amount, 2),
                currency
            )

        else:
            print("Invalid currency code.")

    except requests.exceptions.RequestException as error:
        print("Currency conversion failed:", error)

    except (KeyError, ValueError):
        print("Could not process the currency data.")

def main():
    print("Welcome to my Budget Tracker!")

    manager = BudgetManager()
    manager.load_transactions()

    while True:
        print("\n1. Add Transaction")
        print("2. View Transactions")
        print("3. View Balance")
        print("4. Convert Currency")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Add Transaction selected")
            add_transaction(manager)

        elif choice == "2":
            print("View Transactions selected")
            view_transactions(manager)

        elif choice == "3":
            print("View Balance selected")
            print("Total Income:", manager.calculate_income())
            print("Total Expenses:", manager.calculate_expenses())
            print("Current Balance:", manager.calculate_balance())

        elif choice == "4":
            print("Convert Currency selected")
            convert_currency(manager)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


main()
