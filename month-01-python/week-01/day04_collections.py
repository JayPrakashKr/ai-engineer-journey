# Create a list that stores multiple transaction records.
sample_transactions = [
    # Each dictionary represents one transaction with a category and an amount.
    {"category": "food", "amount": 500},
    {"category": "travel", "amount": 1200},
    {"category": "food", "amount": 300},
    {"category": "shopping", "amount": 2500},
    {"category": "travel", "amount": 800},
]

# Create an empty dictionary to store the total amount for each category.
category_totals = {}

# Loop through every transaction dictionary in the sample_transactions list.
for txn in sample_transactions:
    # Read the category name from the current transaction.
    category = txn["category"]
    # Get the existing total or 0, add this transaction's amount, and save it.
    category_totals[category] = category_totals.get(category, 0) + txn["amount"]

# Loop through each category and its total amount from the dictionary.
for category, total in category_totals.items():
    # Format the total with a comma as a thousands separator and print it.
    print(f"{category}: Rs {total:,}")

# Add all category totals together and print the final grand total.
print(f"Grand total: Rs {sum(category_totals.values()):,}")

print("\nSets and tuples")

categories = {txn["category"] for txn in sample_transactions}
print(f"Unique categories ({len(categories)}): {sorted(categories)}")
print("food in categories:", "food" in categories)

sample_weekdays = ("Mon", "Tue", "Wed", "Thu", "Fri")
print(f"Weekdays: {sample_weekdays}")
print(f"First weekday: {sample_weekdays[0]}, last: {sample_weekdays[-1]}")