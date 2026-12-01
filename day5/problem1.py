class Counter:
    def __init__(self):
        self.count = 0
        self.history = []
    def add(self):
        self.count += 1
        self.history.append(self.count)

# first error is in history varible not write self so correct syntax is self.history()
# second is In add method counter only write only + but the correct syntx is "+=" . 

c = Counter()
c.add()
c.add()

print(c.count)
print(c.history)

