# Define a function that converts a transaction amount into a text category.
def classify_amount(amount):
    if amount >= 10000:
        return "Large"
    elif amount >= 1000:
        return "Medium"
    elif amount > 0:
        return "Small"
    else:
        return "Invalid"


# Define a function that combines all transaction amounts by category.
def calculate_category_totals(transactions):
    # Create an empty dictionary; category names will become its keys.
    totals = {}
    # Visit each transaction in the provided list one at a time.
    for txn in transactions:
        # Read the category name stored in the current transaction dictionary.
        category = txn["category"]
        # Add this amount to the existing category total, starting at zero if unseen.
        totals[category] = totals.get(category, 0) + txn["amount"]
    # Return the completed dictionary of category totals to the caller.
    
    return totals;

# Store example transactions as a list of dictionaries for demonstration.
sample_transactions = [
    # Each dictionary contains the category name and the transaction amount.
    {"category": "food", "amount": 500},
    {"category": "travel", "amount": 1200},
    {"category": "food", "amount": 300},
    {"category": "shopping", "amount": 2500},
    {"category": "travel", "amount": 800},
]

# Iterate over every sample transaction and print its individual details.
for txn in sample_transactions:
    # Format the category and amount, then append the amount classification.
    print(f"{txn['category']}: Rs {txn['amount']:,} -> {classify_amount(txn['amount'])}")

# Calculate a combined total for all transactions sharing the same category.
category_totals = calculate_category_totals(sample_transactions)
# Display the resulting category totals dictionary.
print(category_totals)
# Sum all category totals and format the grand total with an Indian-style label.
print(f"Grand total: Rs {sum(category_totals.values()):,}")