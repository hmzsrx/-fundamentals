class Students:

    def __init__(self):


        self.total_marks = 0
        self.counter = 0

    def add_marks(self,marks):

        if marks <= 0:
            raise ValueError ("inavlid value")

        self.total_marks += marks
        self.counter += 100

    def average(self):

        avg = self.total_marks / self.counter * 100 
        return  avg

obj = Students()
obj.add_marks(90)
obj.add_marks(70)

obj.average()

print(obj.average())
         

