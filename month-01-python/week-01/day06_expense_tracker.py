def add_expense(expenses, category, amount):
    expenses.append({"category": category, "amount": amount})


def show_summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    print("\n--- Expense Summary ---")
    for category, total in totals.items():
        print(f"{category}: Rs {total:,.2f}")
    print(f"Grand total: Rs {sum(totals.values()):,.2f}")


def main():
    expenses = []

    while True:
        print("\n1. Add expense")
        print("2. Show summary")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            category = input("Enter sample category: ").strip().lower()
            amount = float(input("Enter sample amount: "))
            add_expense(expenses, category, amount)
            print("Expense added.")
        elif choice == "2":
            show_summary(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()