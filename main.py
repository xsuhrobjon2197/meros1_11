class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def eat(self):
        print("Eating meat")
        
    def sleep(self):
        print("Sleeping meat")
        
    
class Dog(Animal):
    def __init__(self, breed, bark, info):
        self._breed = breed
        self.bark = bark
        self.info = info
        
    

u1 = Animal("Julian", 18)
u1.eat()
u1.sleep()
