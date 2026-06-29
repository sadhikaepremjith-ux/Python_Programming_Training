#INBUILT OVERLOADING

print(10+20)
print("HELLO"+"GUYS")
print(5*4)
print("Hi"*4)


# CUSTOM OVERLOADING

class Book:
    def __init__(self,pages):
        self.pages=pages
        
    #Magic Method
    def __add__(self,other):
        return self.pages+other.pages
    
b1=Book(200)
b2=Book(300)
print(b1+b2)
