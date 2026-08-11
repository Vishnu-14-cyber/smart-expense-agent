from agent import run_agent
from tools import read_expenses
def main():
    print("=== SmartExpense AI ===")
    print("Expense Categorization Agent\n")
    expenses = read_expenses("data.csv")
    for row in expenses:
        merchant = row["merchant"]
        amount = row["amount"]
        category = run_agent(merchant, amount)
        print(f"Result: {merchant} ₹{amount} → {category}")
        print("-" * 40)
if __name__ == "__main__":
    main()