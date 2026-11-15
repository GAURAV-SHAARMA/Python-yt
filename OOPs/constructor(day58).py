# a constructor is  a special method in a classs used to crete and initialize an object of a class. there are different type of constructors (Default and Parameterized). constructors are invoked automatically when the object of a class is cretaed

class Person:
    
    # constructor everytime called when i create the object like a = person() and b = person()
    def __init__(self , n , O):
        print("Hey I am a Person")
        self.name = n
        self.OCC = O

    def info(self):
        print(f"{self.name} is a {self.OCC}")
        
a = Person("Gaurav" , "Dev") # paramenter going to constructor
b = Person("Divya" , "Hr")

a.info()
b.info()
# a.name = "Divya"
# a.OCC = "Hr"

# a.info()
        