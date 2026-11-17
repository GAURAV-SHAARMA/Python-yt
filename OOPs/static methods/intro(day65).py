#static methods in python are methods that belongs to a class rather than an instance of the class. they are defined using the @staticmethod decorator and do not have access to the instance of the class (self). they are called on the class itseflf  , not on an instance of the class . these are often used to create utility functions that dont need access to instance data 


class Math:
    
    def __init__(self , num):
        self.num = num
        
    def addtonum(self , n):
        self.num = self.num + n    
    
    @staticmethod
    def add(a , b): # no need to use self here no error will occur here by using @staticMethod
    
    # yes it will run outside also no need to pass here why we passed it here beacuase we want it to be shippped with the class   
        return a + b
    

a = Math(5)
print(a.num)
a.addtonum(6)
print(a.num)

result = Math.add(1 , 2)
print(result)    