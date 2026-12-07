# Instance and class variable 

# ->>> class Variable 

class Employee:
    companyName = "Apple" #(class variable)now this is associated with the class and it is same for all the instances(employees)
    noOfEmployees =0
    
    def __init__(self , name):
        self.name = name
        self.raise_amount = 0.02
        # // these are instance varibale associated with the instance and different fir different employees
        Employee.noOfEmployees +=1
        # we will associate the no of Employee with the complte company there is no possibility of creating instance for particular Employee
    def showDetails(self):
        print(f"the name of the employee is {self.name} and the raise amount in {self.noOfEmployees} sized {self.companyName} is {self.raise_amount}")
        
emp1 = Employee("Gaurav")
emp1.raise_amount = 0.01
emp1.companyName = "Apple India" #now it become the instance variable and checked first if instance variable nhi hai then will look fir the class variable
emp1.showDetails() # this will be converted to below wali line  
Employee.companyName = "Google" # new class variable if emp2 instance is not available this new class variable will be used
print(Employee.companyName)

emp2 = Employee("Anurit")
emp2.companyName= "Nestle" # instance variable created
emp2.showDetails()   


#if we remove that (self ) from the showDetails it willl give an error

# Employee.showDetails(emp1)          





# README.md

# Python: Class Variables vs Instance Variables

# ## 1. Class Variables
# - Declared inside a class but outside methods.
# - Shared among all instances (objects).
# - Can be accessed using the class name or an instance.
# - Updating through the class name changes the shared value.

# ```python
# class Employee:
#     companyName = "Apple"  # Class variable
#     noOfEmployees = 0
# ```

# ## 2. Instance Variables
# - Belong to a particular object.
# - Usually defined using `self` inside methods.
# - Each object has its own values.
# - Changing one object's variable does not affect other objects.

# ```python
# def __init__(self, name):
#     self.name = name
#     self.raise_amount = 0.02
# ```

# ## 3. Important Concept: Attribute Lookup

# When accessing `emp1.companyName`, Python:

# 1. First checks the instance for `companyName`.
# 2. If not found, checks the class.

# ```python
# emp1.companyName = "Apple India"
# ```

# This creates an instance variable. It does not modify the original class variable.

# ```python
# Employee.companyName = "Google"
# ```

# This modifies the class variable.

# ## 4. Understanding self
# - `self` refers to the current object.
# - `emp1.showDetails()` automatically passes `emp1` as `self`.
# - `Employee.showDetails(emp1)` does the same explicitly.

# ## Remember
# - **Class Variable:** Common data shared among objects.
# - **Instance Variable:** Individual data belonging to each object.