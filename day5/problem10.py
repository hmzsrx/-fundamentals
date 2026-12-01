from problem7 import wallet


class savingwallet(wallet):

    def __init__(self):
        super().__init__()
        self.withdrawal_count = 0

    def add_interest(self, rate):

        interest = self.balance * rate

        self.balance += interest

        return f"Interest added: {interest}, New balance: {self.balance}"


obj = savingwallet()

print(obj.add_interest(0.10))
print("Current Balance:", obj.balance)
        