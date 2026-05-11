
 #1. Global Dictinory
account = {"name": "Tanveer", "balance": 30000}

# 2. Function: Balance Check
def check_balance():
    # f-string mein brackets ka sahi use: {variable}
    print(f"Current Balance = {account['balance']}")

# 1. Function ko bina 'amount' ke define karein
def deposit():
    # 2. Function ke andar user se input lein
    amt = int(input("Enter amount to deposit: "))
    account["balance"] += amt
    print(f"{amt} deposit successfully!")
    check_balance()


# 4. Function: Withdraw
def withdraw(amount):
    if amount > account["balance"]:
        print(f"Error: Insufficient balance to withdraw {amount}")
    else:
        account["balance"] -= amount
        print(f"{amount} withdrawn successfully!")
        check_balance()

print(f"---- {account['name']}'s Account --- ----")

deposit()
withdraw(200)

#main menu
while True:
    print("\n--- Welcome to Python ATM ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw(670)
    elif choice == "4":
        print("Thank you for using our ATM. Goodbye!")
        break  # Loop khatam karne ke liye
    else:
        print("Invalid choice, please try again.")


