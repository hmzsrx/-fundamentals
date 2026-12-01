class Rectangle:
    def __init__(self, length, height):

        if length <= 0 or height <= 0:
            raise ValueError ("inavlide value")

        self.length = length
        self.height = height

    def area(self):

        return self.length * self.height

    def perimeter(self):

        return 2*(self.length + self.height)

r = Rectangle(3,4)

r.area()
r.perimeter()

print(r.perimeter())
print(r.area())

