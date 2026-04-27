class BudgetManager:
    def __init__(self, data):
        self.data = data

    def get_total_fixed(self):
        """Sums up the must-pay obligations."""
        return sum(self.data["fixed_obligations"].values())

    def get_total_discretionary(self):
        """Sums up all personal and 'fun' spending."""
        return sum(item['amount'] for item in self.data["discretionary_expenses"])

    def get_investable_surplus(self):
        """Calculates: Income - (Fixed + Discretionary)."""
        fixed = self.get_total_fixed()
        discretionary = self.get_total_discretionary()
        return self.data["income"] - fixed - discretionary

    def safety_check(self, new_expense_amount):
        """Checks if a new expense will push the user into a deficit."""
        surplus = self.get_investable_surplus()
        return new_expense_amount <= surplus