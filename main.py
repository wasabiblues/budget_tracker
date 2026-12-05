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


def main():
    print("Welcome to my Budget Tracker!")


main()
