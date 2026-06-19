class Student:
    def __init__(self, name, age):
       self.name = name
       self.age = age
    def display(self,name,age):
        print("name:",name)
        print("Age:",age)
student1 = Student("Alice", 20)
student1.display("sagar",22)