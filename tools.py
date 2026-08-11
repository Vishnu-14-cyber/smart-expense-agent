import ollama
def categorize_expense(merchant, amount):
    prompt = f"""
    Categorize this expense into one category:
    Food, Shopping, Transport, Medical, Bills, Entertainment, or Other.
    Merchant: {merchant}
    Amount: ₹{amount}
    Give only the category name.
    """
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response["message"]["content"].strip()
def read_expenses(filename):
    import csv
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        return list(reader)