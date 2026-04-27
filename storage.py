import json
import os

DATA_FILE = "budget_data.json"

def load_data():
    """Loads budget data from the JSON file or returns a default template."""
    if not os.path.exists(DATA_FILE):
        return {
            "income": 0,
            "fixed_obligations": {
                "housing": 0,
                "utilities": 0,
                "transportation": 0,
                "food": 0,
                "other": 0
            },
            "discretionary_expenses": [],
            "savings_investments": []
        }
    
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    """Saves the budget dictionary to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)