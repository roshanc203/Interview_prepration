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

# static method: A method that does not access or modify the attributes of the class or instance.
# It is defined using the @staticmethod decorator.

# Example of class with methods
class Circle:
    """This is a simple class"""
    def n1(self):
        print("This is instance method")
    @staticmethod
    def n2(cls):
        print("This is class method")
    @classmethod
    def n3(cls):
        print("This is static method")
c = Circle() # object
c.n1() # This is instance method
Circle.n2() # This is class method
Circle.n3() # This is static method
    

# Class Variable:-
# A variable that is shared by all instances of a class.
# It is defined within the class but outside of any method.
# It is accessed using the class name or the instance name.
# It is used to store data that is common to all instances of the class.
# It is used to define constants that are shared by all instances of the class.
# 
# Example of class variable
class Dog:
    """This is a simple class"""
    species = "Canis familiaris" # class variable
    def __init__(self, name, age): # constructor
        """This is a constructor"""
        self.name = name # attribute
        self.age = age # attribute
    def display(self):
        """This function displays the name and age of the dog"""
        print("Name:", self.name)
        print("Age:", self.age)
        print("Species:", Dog.species) # accessing class variable using class name

# Example of Class,global, local variable and method
class Car:
    """This is a simple class"""
    wheels = 4 # class variable
    def __init__(self, make, model): # constructor
        """This is a constructor"""
        self.make = make # attribute
        self.model = model # attribute
    def display(self):
        """This function displays the make and model of the car"""
        print("Make:", self.make)
        print("Model:", self.model)
        print("Wheels:", Car.wheels) # accessing class variable using class name
        x=10 # local variable
        print("Local variable:",x) # Local variable: 1  
        print("Global variable:",y) # Global variable: 20
y=20 # global variable
c1 = Car("Toyota", "Camry") # object
c1.display() # Make: Toyota Model: Camry Wheels: 4 Local variable: 10 Global variable: 20


