# classes are a  way to define custom data types that can store data and define function that can manipulate data. One type of methhod that can be definedwithin a class is called a method

# it is found to the class not to the instance 


class Employee:
    company = "Apple"
    
    def show(self):
        print(f"the name is {self.name} and the company is {self.company}")
    
    @classmethod
    #this will let change of the company name   , and now (print(Employee.company)) will show the changedd company name
    def changeCompany(cls , newCompany):
        cls.company = newCompany   #cls is genarl word can be anything (self , go , anything)
        # by default first argumnet (cls) is passed as an instance but on applying classMEthod decorator cls is passed as an class 
        
e1 = Employee()
e1.name = "Gaurav"  
e1.show()          
e1.changeCompany("Tesla")
e1.show()

print(Employee.company)


