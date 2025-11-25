class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def avg(self):
        return sum(self.marks) / len(self.marks)

s = Student("Varun", 1, [80, 90, 85])
print(s.avg())
