# Inheritance in Python
# Aquairing properties and behaviors (methods) from a parent class to a child class is called inheritance.
# It is a way to reuse code and create a hierarchical relationship between classes.
# It allows us to create a new class that is a modified version of an existing class.
# The existing class is called the parent class or base class.
# The new class is called the child class or derived class.


# There are few Type:-
# 1. Single Inheritance: 
# A child class inherits from a single parent class.

class Parent:
    def display(self):
        print("This is parent class")
class Child(Parent):
    def show(self):
        print("This is child class")
c = Child()
c.display() # This is parent class  
c.show() # This is child class

class Car:
    def display(self):
        print("This is parent class") 
class Bike(Car):
    def show(self):
        print("This is child class")
b = Bike()
b.display() # This is parent class
b.show() # This is child class

# ---------------------------------------------------------------------

# 2. Multiple Inheritance:
# A child class inherits from multiple parent classes.
class Parent1:
    def display1(self):
        print("This is parent1 class")
class Parent2:
    def display2(self):
        print("This is parent2 class")
class Child(Parent1, Parent2):
    def show(self):
        print("This is child class")
c = Child()
c.display1() # This is parent1 class
c.display2() # This is parent2 class
c.show() # This is child class

# 3. Multilevel Inheritance:
# A child class inherits from a parent class, which in turn inherits from another parent class.
class GrandParent:
    def display1(self):
        print("This is grandparent class")
class Parent(GrandParent):
    def display2(self):
        print("This is parent class")
class Child(Parent):
    def show(self):
        print("This is child class")
c = Child()
c.display1() # This is grandparent class
c.display2() # This is parent class
c.show() # This is child class

# 4. Hierarchical Inheritance:
# Multiple child classes inherit from a single parent class.
class Parent:
    def display(self):
        print("This is parent class")
class Child1(Parent):
    def show1(self):
        print("This is child1 class")
class Child2(Parent):
    def show2(self):
        print("This is child2 class")
c1 = Child1()
c1.display() # This is parent class
c1.show1() # This is child1 class
c2 = Child2()
c2.display() # This is parent class
c2.show2() # This is child2 class


