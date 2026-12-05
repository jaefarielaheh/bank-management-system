from bank import Bank

bank = Bank()

while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Show Balance")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        name = input("Enter your name: ")
        number = input("Enter account number: ")

        if bank.create_account(name, number):
            print("Account created successfully!")
        else:
            print("Account already exists!")

    elif choice == "2":

        number = input("Account number: ")
        account = bank.find_account(number)

        if account:
            amount = float(input("Deposit amount: "))

            if account.deposit(amount):
                print("Deposit successful!")
            else:
                print("Invalid amount!")

        else:
            print("Account not found!")

    elif choice == "3":

        number = input("Account number: ")
        account = bank.find_account(number)

        if account:
            amount = float(input("Withdraw amount: "))

            if account.withdraw(amount):
                print("Withdraw successful!")
            else:
                print("Insufficient balance or invalid amount!")

        else:
            print("Account not found!")

    elif choice == "4":

        number = input("Account number: ")
        account = bank.find_account(number)

        if account:
            print("Balance:", account.show_balance())
        else:
            print("Account not found!")

    elif choice == "5":

        print("Goodbye!")
        break

    else:
        print("Invalid option!")