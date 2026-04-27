import pytest
from budget_logic import BudgetManager

def test_total_fixed_calculation():
    # Testing our new Housing, Food, Utilities categories
    data = {
        "income": 1000,
        "fixed_obligations": {
            "housing": 500, 
            "food": 100, 
            "utilities": 50, 
            "transportation": 50, 
            "other": 0
        },
        "discretionary_expenses": []
    }
    manager = BudgetManager(data)
    # 500 + 100 + 50 + 50 = 700
    assert manager.get_total_fixed() == 700

def test_investable_surplus_logic():
    data = {
        "income": 2000,
        "fixed_obligations": {
            "housing": 1000, 
            "food": 200, 
            "utilities": 0, 
            "transportation": 0, 
            "other": 0
        },
        "discretionary_expenses": [{"name": "Movies", "amount": 100}]
    }
    manager = BudgetManager(data)
    # 2000 - 1200 - 100 = 700
    assert manager.get_investable_surplus() == 700

def test_safety_check_pass():
    data = {
        "income": 1000,
        "fixed_obligations": {"housing": 500, "food": 0, "utilities": 0, "transportation": 0, "other": 0},
        "discretionary_expenses": []
    }
    manager = BudgetManager(data)
    # Surplus is 500. $200 should pass.
    assert manager.safety_check(200) is True

def test_safety_check_fail():
    data = {
        "income": 1000,
        "fixed_obligations": {"housing": 500, "food": 0, "utilities": 0, "transportation": 0, "other": 0},
        "discretionary_expenses": []
    }
    manager = BudgetManager(data)
    # Surplus is 500. $600 should fail.
    assert manager.safety_check(600) is False

def test_empty_discretionary_list():
    data = {
        "income": 1000,
        "fixed_obligations": {"housing": 500, "food": 0, "utilities": 0, "transportation": 0, "other": 0},
        "discretionary_expenses": []
    }
    manager = BudgetManager(data)
    assert manager.get_total_discretionary() == 0