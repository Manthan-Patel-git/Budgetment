import argparse
from storage import load_data, save_data
from budget_logic import BudgetManager

def main():
    parser = argparse.ArgumentParser(description="Budgetment: Personal Finance CLI")
    subparsers = parser.add_subparsers(dest="command")

    # SETUP Command
    setup_parser = subparsers.add_parser("setup", help="Initialize monthly income and fixed costs")
    setup_parser.add_argument("--income", type=float, required=True)
    setup_parser.add_argument("--housing", type=float, default=0)
    setup_parser.add_argument("--utilities", type=float, default=0)
    setup_parser.add_argument("--transport", type=float, default=0)
    setup_parser.add_argument("--food", type=float, default=0)
    setup_parser.add_argument("--other", type=float, default=0)

    # ADD Command
    add_parser = subparsers.add_parser("add", help="Add a discretionary expense")
    add_parser.add_argument("--name", type=str, required=True)
    add_parser.add_argument("--amount", type=float, required=True)

    # REPORT Command
    subparsers.add_parser("report", help="Show current budget status")

    args = parser.parse_args()
    data = load_data()
    manager = BudgetManager(data)

    if args.command == "setup":
        data["income"] = args.income
        data["fixed_obligations"] = {
            "housing": args.housing,
            "utilities": args.utilities,
            "transportation": args.transport,
            "food": args.food,
            "other": args.other
        }
        # Ensure our preferred list naming is initialized
        if "savings_investments" not in data:
            data["savings_investments"] = []
            
        save_data(data)
        print(f"✅ Budget Setup Complete! Income: ${args.income:.2f}")

    elif args.command == "add":
        # Run the Safety Check logic
        if not manager.safety_check(args.amount):
            surplus = manager.get_investable_surplus()
            print(f"⚠️  SAFETY CHECK: This ${args.amount:.2f} expense exceeds your surplus (${surplus:.2f}).")
            confirm = input("This will leave you with $0 for savings/investing. Proceed? (y/n): ")
            if confirm.lower() != 'y':
                print("❌ Expense cancelled.")
                return

        data["discretionary_expenses"].append({"name": args.name, "amount": args.amount})
        save_data(data)
        print(f"💰 Logged {args.name}: ${args.amount:.2f}")

    elif args.command == "report":
        fixed_total = manager.get_total_fixed()
        discretionary_total = manager.get_total_discretionary()
        
        # Intermediate Calculation (Safe to Spend)
        safe_to_spend = data['income'] - fixed_total
        
        # Final Surplus
        final_surplus = manager.get_investable_surplus()

        print("\n" + "="*40)
        print("        BUDGETMENT WATERFALL REPORT")
        print("="*40)
        print(f"1. Total Monthly Income:      ${data['income']:10.2f}")
        print(f"2. Fixed Obligations:        -${fixed_total:10.2f}")
        print("-" * 40)
        print(f"   REMAINING (Safe-to-Spend):  ${safe_to_spend:10.2f}")
        print("-" * 40)
        print(f"3. Discretionary Spent:      -${discretionary_total:10.2f}")
        print("-" * 40)
        
        if final_surplus >= 0:
            print(f"   FINAL SURPLUS TO SAVE OR INVEST:    ${final_surplus:10.2f} ✅")
        else:
            print(f"   CURRENT DEFICIT:           -${abs(final_surplus):10.2f} 🛑")
        print("="*40 + "\n")

if __name__ == "__main__":
    main()