# Budgetment: Personal Finance CLI

**Budgetment** is a robust command-line interface (CLI) tool designed to help users take control of their finances using a "Waterfall" cash-flow model. Unlike traditional trackers that simply list expenses, Budgetment prioritizes your financial health by automatically calculating your "Safe-to-Spend" balance after accounting for fixed obligations. This ensures that you have a clear picture of your discretionary spending power while keeping your long-term savings and investment goals in focus.

The tool solves the common problem of "lifestyle creep" and overspending by implementing a proactive Safety Check. By analyzing your monthly income against housing, utilities, transportation, and food costs, Budgetment provides real-time feedback on every discretionary purchase. Whether you are a student managing a strict budget or a professional looking to maximize your investable surplus, Budgetment turns complex financial data into actionable insights directly from your terminal.

---

## Installation

### Prerequisites
- **Python 3.8 or higher**
- **pip** (Python package installer)

### Step-by-Step Setup

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/Budgetment.git]
   cd Budgetment

2. **Create and Activate a Virtual Environment:**
   ```bash
   # Create the environment
   python -m venv venv

   # Activate on Windows
   .\venv\Scripts\activate

   # Activate on Mac/Linux
   source venv/bin/activate

3. **Install Dependencies:**
   ```bash
   pip install pytest

## Usage

Budgetment uses a sub-command structure to manage your financial data. All information is persisted locally in a `budget_data.json` file.

### Initial Setup

### 1. Income & Fixed Expenses
Initialize your monthly income and your fixed obligations and expenses (Housing, Utilities, Transportation, Food, and Other).
```bash
python main.py setup --income 4500 --housing 1200 --utilities 150 --transport 250 --food 500 --other 100
```

### 2. Log Non-Fixed Expenses
Add a discretionary expense. The app will perform a Safety Check to see if you have enough remaining surplus.
```bash
python main.py add --name "Videogame" --amount 50.00
```

### 3. Generate Report
View your financial "Waterfall" to see exactly where your money stands.

```bash
python main.py report
```

## Examples

### Example 1: Monthly Initialization
Setting up a budget for a user with $5,000 income and moderate expenses.

**Command:** `python main.py setup --income 5000 --housing 1500 --food 600`

**Output:** ✅ Budget Setup Complete! Income: $5000.00

### Example 2: The Safety Check in Action
The app prevents overspending by comparing the new expense against the available surplus.

**Command:** `python main.py add --name "New Laptop" --amount 3000`

**Output:** ⚠️  SAFETY CHECK: This $3000.00 expense exceeds your surplus ($2300.00).
This will leave you with $0 for savings/investing. Proceed? (y/n):

### Example 3: Waterfall Report
Viewing the summary of total cash flow and investable surplus.

**Command:** `python main.py report`

**Output:**
```
========================================
        BUDGETMENT WATERFALL REPORT
========================================
1. Total Monthly Income:      $   5000.00
2. Fixed Obligations:        -$   2700.00
----------------------------------------
   REMAINING (Safe-to-Spend):  $   2300.00
----------------------------------------
3. Discretionary Spent:      -$     65.00
----------------------------------------
   FINAL SURPLUS TO SAVE OR INVEST: $ 2235.00 ✅
========================================
```


## Tests
This project includes a suite of unit tests to ensure mathematical accuracy and logic validation. To run the tests, ensure pytest is installed and run:
pytest

## CI/CD Integration
This repository is configured with GitHub Actions. On every push to the main branch, the test suite is automatically executed to ensure code integrity and functional requirements are met.


## Known Limitations or Future Ideas
**Multi-Month Support:** Current version tracks a single month's snapshot. Future versions will include historical archiving.
**Data Visualization:** Integrating simple ASCII bar charts to visualize the percentage of income spent across categories.