expenses = []

while True:
    print("/nPythom Expense Tracker")
    print("1. Add an expense")
    print("2. View Expense")
    print("3. Show Total")
    print("4. Quit")

    choice = input("Choose an option between 1-4 please:")

    if choice == "1":
        name = input("What was the expense?")
        try:
            amount = float(input("How much did it cost? R"))
        except ValueError:
            print("Please enter a number for the account.")
            continue

        expenses.append({"name": name, "amount": amount})
        print("Expenses have been successfully added")

    elif choice == "2":
        if not expenses:
            print("You have not added any expenses yet please do so.")
        else:
            for number, expense in enumerate(expenses, start=1):
                print(f"{number}. {expense['name']}: R{expense['amount']:.2f}")

    elif choice =="3":
        total = sum(expense["amount"] for expese in expenses)
        print(f"Total expenses: R{total:.2f}")

    elif choice == "4":
        print("Goodbe thank you")
        break

    else:
        print("Choose 1, 2, 3, 4.")

                
