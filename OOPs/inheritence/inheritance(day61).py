# inheritance ->>>> 
# when  a class derived from another class , the child class will inherit alll the public ad protected properties or method of the oarent class

class Employee:
    def __init__(self , name , id):
        self.name = name
        self.id = id

    def showDetails(self):    
        print(f"the name of Employee: {self.id} is {self.name}")

class Programmer(Employee):  #derived class
    def showLanguage(self):
        print("The default language is Python")

e = Employee("Rohan Das" , 101)        
e.showDetails()

e1 = Employee("Gaurav" , 102)        
e1.showDetails()
e1 = Programmer("Gaurav" , 102)        
e1.showLanguage()


