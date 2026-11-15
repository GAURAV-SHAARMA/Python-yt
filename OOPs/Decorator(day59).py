#Decorator ->>> function retiurning a function

#these are versatile and powerful tool that alllows you to modify behavior of funtions and methods



def greet(fx):
    def mfx(*args , **kwargs):#modified fx
        print("Good Morning")
        fx(*args , **kwargs)
        print("Thanks for usnig this function")
    return mfx

@greet  #if we not using this then we can use greet(hello)() at last line 
def hello():
    print("Hello world")

@greet
def add(a , b):
    print(a+b)

# greet(hello)()
hello()

greet(add)(2  , 5)  # here if we havent used that (*args  , **kwargs then this will give an error as argument will not react to the mfx)


