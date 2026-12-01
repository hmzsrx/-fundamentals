class Product:
    def __init__(self, name , price):
        self.name = name
        self.price = price

    def __str__(self):

       return  f"{self.name} (RS {self.price})"

obj = Product("hamza", 1200)
print(obj)
        