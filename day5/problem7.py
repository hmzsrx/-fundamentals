class wallet:

    def __init__(self):
        self.balance = 1000
        self.history = [self.balance]
        #self.menu()

    
    def menu(self):

        while True:

            menu = input(
                """
                Welcome In my ATM

                1) Deposit amount
                2) Withdraw amount
                3) Check history
                4) add interest
        
                5) Exit

                Enter choice:
                """
            )

            if menu == "1":
                print(self.deposite())

            elif menu == "2":
                print(self.withdrawl())

            elif menu == "3":
                print(self.history)

            elif menu == "4":
                print(self.add_interest)

            elif menu == "5":
                print("Thank you for using ATM")
                break

            else:
                print("Invalid choice")

            print("Transaction History:", self.history)

        

    def deposite(self):

        dep_amount = int(input("enter deposite amount"))

        if dep_amount <= 0:
            raise ValueError ("enetr must a valid amount")

        self.balance = dep_amount + self.balance

        self.history.append(("deposite ", dep_amount , "total_amount:", self.balance))

        return f"your new balance is {self.balance}"

    def withdrawl(self):
        withdrawl_amount = int(input("enter withdrwal amount"))

        if withdrawl_amount > self.balance:
            return "your account balance is less then you ask"

        new_balance = self.balance - withdrawl_amount

        self.history.append(withdrawl_amount)

        self.balance = new_balance

        return f"your remaing balance is {new_balance}"

   
      




