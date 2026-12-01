class Product:

    def __init__(self, name , amount):
        self.name = name
        self.amount = amount


    def __str__(self):

       return  f"Product {self.name} , {self.amount}"

class cart:
    def __init__(self):
        self.items = []
      

    def add_product(self, Product, qun):
        self.items.append((Product, qun))

    def total(self):
        self.count = 0

        for product, qun in self.items:
            self.count += product.amount * qun

        return self.count

    def remove(self,name):

        for item in self.items:
            if item[0].name == name:
                self.items.remove(item)
            

obj = cart()
obj.add_product(Product("mouse" , 1200) , 2)
obj.add_product(Product("pen", 50) , 4)
obj.remove("pen")
obj.total()

print(obj.items)
print(obj.total())

for product, qun in obj.items:
    print(f"{product}, {qun}")
