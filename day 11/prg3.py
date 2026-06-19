class student:
    def __init__(self,name,age):
        self.name=name 
        self.age=age
    def display(self,name,age):
        print("name:",self.name)
        print("age:",age)
student1=student("alice",20)
student1.display("sai",22)

