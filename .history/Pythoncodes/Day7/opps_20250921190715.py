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

