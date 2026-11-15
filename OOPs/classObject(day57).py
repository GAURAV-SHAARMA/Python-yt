class Person:
    name = "Gaurav"
    occupation = "Softare dev"
    netWorth = 10
    
    def info(self):
        print(f"{self.name} is a {self.occupation}")
        
    #self parameter ->> is a reference to the current instance of the class and is used to access the variable that belongs to thr class    
    
a = Person() 
a.name = "Anurit"   
a.occupation = "Accoutant"

b = Person()
b.name = "Ronak"
b.occupation = "Hr"

# print(a.name , a.occupation)
a.info() #now Gaurav is a Software dev will be printed if we uncomment things after a = Person() then it will take updated value
b.info()