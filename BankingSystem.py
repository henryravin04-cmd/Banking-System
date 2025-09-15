class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f" Deposited: ${amount}. New Balance: ${self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f" Withdrawn: ${amount}. New Balance: ${self.balance}")
        else:
            print(" Insufficient balance.")

    def check_balance(self):
        print(f" Account Balance: ${self.balance}")


def menu():
    account = BankAccount("Ravin Hansaja")
    while True:
        print("\n===== 🏦 Banking System Menu =====")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == "1":
            amt = float(input("Enter deposit amount: "))
            account.deposit(amt)

        elif choice == "2":
            amt = float(input("Enter withdrawal amount: "))
            account.withdraw(amt)

        elif choice == "3":
            account.check_balance()

        elif choice == "4":
            print(" Exiting Banking System.")
            break
        else:
            print(" Invalid choice.")


if __name__ == "__main__":
    menu()
