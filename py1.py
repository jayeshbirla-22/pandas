
class ATM:

    def __init__(self, balance: float):
        self.balance: float = balance

    def check_balance(self):
        print("Your balance is:", self.balance)

    def deposit(self, amount): # type: ignore
        if amount > 0:
            self.balance += amount
            print("Money deposited successfully!")
            print("New balance:", self.balance) # type: ignore
        else:
            print("Invalid amount!")

    def withdraw(self, amount): # type: ignore
        if amount <= 0:
            print("Invalid amount!")
        elif amount <= self.balance:
            self.balance -= amount
            print("Please collect your money.")
            print("Remaining balance:", self.balance) # type: ignore
        else:
            print("Insufficient balance!")

    def menu(self):
        while True:
            print("\n===== ATM MACHINE =====")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.check_balance()

            elif choice == "2":
                amount = float(input("Enter deposit amount: "))
                self.deposit(amount) # type: ignore

            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))
                self.withdraw(amount) # type: ignore

            elif choice == "4":
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid choice!")


# Creating object
atm1 = ATM(10000)

# Calling menu method
atm1.menu()
