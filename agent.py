import json
from tools import categorize_expense
def run_agent(merchant, amount, max_iterations=3):
    for iteration in range(1, max_iterations + 1):
        print(f"\nIteration {iteration}")
        print(f"Perceive: {merchant} - ₹{amount}")
        print("Plan: Ask the LLM to categorize the expense.")
        try:
            category = categorize_expense(merchant, amount)
            print(f"Observe: {category}")
            if category:
                log_data = {
                    "iteration": iteration,
                    "thought": "Categorize the expense using the LLM.",
                    "action": "categorize_expense",
                    "observation": category,
                    "status": "success"
                }
                with open("logs.jsonl", "a") as file:
                    file.write(json.dumps(log_data) + "\n")
                return category
        except Exception as error:
            print(f"Tool failed: {error}")
            log_data = {
                "iteration": iteration,
                "action": "categorize_expense",
                "observation": str(error),
                "status": "failed"
            }
            with open("logs.json", "a") as file:
                file.write(json.dumps(log_data) + "\n")
    return "Other"