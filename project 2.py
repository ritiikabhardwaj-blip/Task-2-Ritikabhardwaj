# Expense Tracker Project
# DecodeLabs Project 2

expenses = []
total = 0

print("===== EXPENSE TRACKER =====")

while True:
    user_input = input("Enter expense amount (or type 'done' to finish): ")

    if user_input.lower() == "done":
        break

    try:
        expense = float(user_input)

        if expense < 0:
            print("Expense cannot be negative!")
            continue

        expenses.append(expense)
        total += expense

        print(f"Expense Added: ₹{expense}")

    except ValueError:
        print("Please enter a valid number!")

print("\n===== EXPENSE REPORT =====")

if len(expenses) == 0:
    print("No expenses entered.")
else:
    average = total / len(expenses)
    highest = max(expenses)
    lowest = min(expenses)

    print(f"Total Expenses Entered : {len(expenses)}")
    print(f"Total Amount Spent     : ₹{total:.2f}")
    print(f"Average Expense        : ₹{average:.2f}")
    print(f"Highest Expense        : ₹{highest:.2f}")
    print(f"Lowest Expense         : ₹{lowest:.2f}")

    print("\nExpense List:")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. ₹{expense:.2f}")

print("\nThank you for using Expense Tracker!")