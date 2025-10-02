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
