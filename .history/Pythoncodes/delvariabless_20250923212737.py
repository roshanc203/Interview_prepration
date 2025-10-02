a=100
b=200

print(a,b)

del a
del b       

print(a,b) # NameError: name 'a' is not defined

# Constructors and Destructors in Python
class Test:
    def __init__(self):
        print("This is constructor")
    def __del__(self):
        print("This is destructor")
t = Test()
del t # This is destructor
# When the object is deleted, the destructor is called automatically
# when the object goes out of scope, the destructor is called automatically
# when the program ends, the destructor is called automatically
# when the reference count of the object becomes zero, the destructor is called automatically
# when the garbage collector runs, the destructor is called automatically

class Employee:
    def __init__(self, name, id,sal):
        self.name = name
        self.age = id
        self.sal = sal
    def display(self):
        print("Name:", self.name)
        print("id:", self.id)
        print("Salary:", self.sal)

a=input("Enter name:")
b=input("Enter id:")
c=input("Enter salary:")
e1=Employee(a, b, c)

e1.display()
del e1
# Name: John id: 101 Salary: 50000

# String Constructor
class String:
    def __init__(self, str):
        self.str = str
    def display(self):
        print("String:", self.str)
s = input("Enter string:")
s1 = String(s)
s1.display()
del s1
# Enter string:Hello
