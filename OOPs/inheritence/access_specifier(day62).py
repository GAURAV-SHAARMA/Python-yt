
#access Specifier (are used to limit the access of class variables and class methods outside of class while implementing the concepts of inheritance)


# 1. public -> all the varibles and methods in python are by default public , any instance variable in a class followed by  the 'self' keyword like self.var_name are public specified

# class Employee:
#     def __init__(self):
#         self.name = "Gaurav"

# a = Employee()
# print(a.name) # accessable from here 


# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# 2. private ->>>
 
#By definition, Private members of a class (variables or methods) are those members which are only accessible inside the class. We cannot use private members outside of class.

# In Python, there is no strict concept of "private" access modifiers like in some other programming languages. However, a convention has been established to indicate that a variable or method should be considered private by prefixing its name with a double underscore (__). This is known as a "weak internal use indicator" and it is a convention only, not a strict rule. Code outside the class can still access these "private" variables and methods, but it is generally understood that they should not be accessed or modified.


# class Employee:
#     def __init__(self):
#         self.__name = "Gaurav"

# a = Employee()
# print(a.name) # now not accessable from here (__ due to this)

# print(a._Employee__name) # now it get accessed by using this indeirectly 

# it is called as name mangling(a feature that protects class-private and superclass-private attributes from accidental overwriting. It explains how class-private attributes are prefixed with a single underscore and superclass-private attributes with a double underscore.)

# print(a.__dir__())
 
# 3. protected ->>> 

# In object-oriented programming (OOP), the term "protected" is used to describe a member (i.e., a method or attribute) of a class that is intended to be accessed only by the class itself and its
# subclasses. In Python, the convention for indicating that a member is protected is to prefix its name with a single underscore (_). For example, if a class has a method called _my_method, it is indicating that the method should only be accessed by the class itself and its subclasses. It's important to note that the single underscore is just a naming convention, and does not actually provide any protection or restrict access to the member. The syntax we follow to make any variable protected is to write variable name followed by a single underscore (_) ie. _varName.



class Student :
    def __init__(self):
        self._name = "Harry"
        
    def _funName(self): # protected method
        return "CodeWithHarry"
    
class Subject(Student): #inherited class
    pass

obj = Student()
obj1 = Subject()
print(dir(obj))
# calling by object of Student class

print(obj._name)
print(obj._funName( ))

# calling by object of Subject class

print(obj1._name)
print(obj1._funName())