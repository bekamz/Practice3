class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("My name is", self.name)

s1 = Student("Bekzhan", 20)
s1.introduce()