#Opps in Python

# Class :- 
# Class  is a blueprint for creating objects. 
# It defines a set of attributes and methods that the created objects will have.
# Class is a user-defined data type.
# It is a collection of variables (attributes) and functions (methods).
# Class does not allocate memory.


# Object :-
# Object is an instance of a class.
# Object is a real-world entity.
# Object is created using the class.
# Object allocates memory.
# Object is used to access the attributes and methods of the class.
# Object is used to store data and perform operations on that data.
# Object is used to represent real-world entities in a program.


# function vs method
# Function is a block of code that performs a specific task.

# Method is a function that is associated with an object.

# Example of Class and Object :-

class Myclass: # class
    """This is a simple class"""
    def myfun(self): # method # Self is a reference to the current instance of the class
        """This function prints Hello World"""
        print("Hello World")
    def display(self):
        pass    

mc=Myclass() # object
mc.myfun() # Hello World
mc.display() # None 


# Example of class with constructor and attributes
class Person:
    """This is a simple class"""
    def __init__(self, name, age): # constructor
        """This is a constructor"""
        self.name = name # attribute
        self.age = age # attribute
    def display(self):
        """This function displays the name and age of the person"""
        print("Name:", self.name)
        print("Age:", self.age)
p1 = Person("John", 30) # object
p1.display() # Name: John Age: 30
p2 = Person("Alice", 25) # object
p2.display() # Name: Alice Age: 25


# 2 types of methods we can define in a class
# Instance method: A method that is associated with an instance of a class. 
# It can access and modify the attributes of the instance.
# Class method: A method that is associated with the class itself. 
# It can access and modify the attributes of the class. It is defined using the @classmethod decorator.

# Example of class with methods
class Circle:
    """This is a simple class"""
    