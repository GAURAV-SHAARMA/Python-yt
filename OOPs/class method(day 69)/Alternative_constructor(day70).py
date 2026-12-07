# class Methods as Alternative Constructors


class Employee:
    def __init__(self , name , salary):
        self.name = name
        self.salary = salary
        
    @classmethod
    def fromStr(cls , string):   # cls is same as Employee
        return cls(string.split("-")[0] , string.split("-")[1])    
        
e = Employee("Gaurav" , 12000)
print(e.name)
print(e.salary)        

string = "Harry-12000"
e2 = Employee.fromStr(string)
print(e2.name)
print(e2.salary)     
        






# Python: Class Methods as Alternative Constructors

## 1. What is a Class Method?
# - A class method is a method that belongs to the class rather than a particular instance.
# - It is defined using the `@classmethod` decorator.
# - It takes `cls` as its first parameter instead of `self`.
# - `cls` refers to the current class.

# ## 2. What is an Alternative Constructor?
# - An alternative constructor allows us to create objects using a different input format.
# - It provides another way to initialize an object without directly calling `__init__()`.

# ## 3. Example

# ```python
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     @classmethod
#     def fromStr(cls, string):
#         return cls(string.split("-")[0],
#                    string.split("-")[1])

# e = Employee("Gaurav", 12000)

# print(e.name)
# print(e.salary)

# string = "Harry-12000"
# e2 = Employee.fromStr(string)

# print(e2.name)
# print(e2.salary)
# ```

# ## 4. How Does It Work?

# 1. `@classmethod` converts the method into a class method.
# 2. `cls` represents the Employee class.
# 3. `fromStr()` receives a string such as `"Harry-12000"`.
# 4. `split("-")` separates the name and salary.
# 5. `return cls(...)` creates and returns a new Employee object.

# ## 5. Important Points
# - `self` refers to the current instance.
# - `cls` refers to the current class.
# - Class methods are called using the class name.
# - They are commonly used as alternative constructors.
# - `return cls(...)` creates an object of the class.

# ## Remember

# **Normal Constructor:** Creates an object using separate arguments.

# ```python
# e = Employee("Gaurav", 12000)
# ```

# **Alternative Constructor:** Creates an object using a different input format.

# ```python
# e2 = Employee.fromStr("Harry-12000")
# ```

# Both create Employee objects, but the input format is different.