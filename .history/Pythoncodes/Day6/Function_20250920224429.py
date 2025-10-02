# Function 
# A function is a block of code which only runs when it is called. 
# You can pass data, known as parameters, into a function.
# A function can return data as a result.
# In Python a function is defined using the def keyword.
# Function is reusable block of code
# Function is used to perform a specific task
# Function is used to avoid repetition of code
# Function is used to make code more organized and readable
# Function is used to break down a large program into smaller and manageable parts
# Function is used to improve code reusability
# Function is used to improve code maintainability
# Function is used to improve code modularity

# Example of function :-
def myfun(): # without arguments
    
    """This function prints Hello World"""
    print("Hello World")
myfun() # Hello World

def greet(name): # with arguments
    
    """This function greets to the person passed in as a parameter"""
    print("Hello, " + name + ". Good morning!")

greet("John") # Hello, John. Good morning!
greet("Alice") # Hello, Alice. Good morning!
greet("Bob") # Hello, Bob. Good morning!

def add(a, b): # with return value
    """This function returns the sum of two numbers"""
    return a + b
sum=add(19,30)
print("The sum is:",sum) # The sum is: 49
result=add(10,20)
print("The sum is:",result) # The sum is: 30


def factorial(n): # factorial of a number
    """This function returns the factorial of a number"""
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)

# take input from user for factorial
num=int(input("Enter a number: "))
print("The factorial is:",factorial(num)) # The factorial is: 120

# Function with default arguments
def greet1(name, msg="Good morning!"):
    """This function greets to the person with the provided message"""
    print("Hello, " + name + '. ' + msg)
greet1("John") # Hello, John. Good morning!
greet1("Alice", "How do you do?") # Hello, Alice. How do you do?


# Global &  Local Variables 
# Global variable: A variable that is defined outside of a function and can be accessed inside and outside of the function
# Local variable: A variable that is defined inside a function and can only be accessed inside the function
 
x=10 # global variable
def myfun1():
    y=5 # local variable
    print("The value of x is:",x) # The value of x is: 10
    print("The value of y is:",y) # The value of y is: 5