# Getter: A getter is a method used to access or retrieve the value of a private or protected attribute of a class.

# Setter: A setter is a method used to update or modify the value of an attribute, usually with some validation or additional logic.

# In simple words:
# - Getter → Gets the value.
# - Setter → Sets or updates the value.


class MyClass:
    def __init__(self , value):
        self._value = value
        
# self._value stores the value passed during object creation.
# The single underscore _ indicates that the attribute is intended for internal use (protected convention).

    def show(self):
        
        print(f"Value is {self._value}")
        
    @property    #getter
    # @property converts the method into a property.
    # It allows us to access a method like an attribute.
    # It returns 10 times the actual _value.
    def ten_value(self):
        return 10 * self._value

    @ten_value.setter
    def ten_value(self, new_value):
            self._value = new_value/10
    
obj = MyClass(10) 
obj.ten_value = 67
print(obj.ten_value)
obj.show()



# Execution flow
# 1. Object creation
   
#    obj = MyClass(10)
#    _value = 10
# 2. Setter is called
   
#    obj.ten_value = 67
   
#    Calculation: 67 / 10 = 6.7
#    _value = 6.7
# 3. Getter is called
   
#    print(obj.ten_value)
   
#    Calculation: 10 × 6.7 = 67
#    Returns 67.0
# 4. Show method is called
   
#    obj.show()
   
#    Prints the actual _value, which is 6.7.