expenses = []

def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense

    return total

while True:
    print("\EXPENSE TRACKER ")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Total spent")
    print("4. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        expenses.append(amount)
        print("Expense added!")

    elif choice == "2":
        for expense in expenses:
            print(expense)

    elif choice == "3":
        print("Total spent:", calculate_total(expenses))

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")