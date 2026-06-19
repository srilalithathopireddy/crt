class Dog:
    def __init__(self,color,name):
        self.color=color 
        self.name=name 
    def eat(self):
        print(f'{self.name} is eating')
d1=Dog("black","tara")
print(d1.color)
print(d1.name)
d1.eat()