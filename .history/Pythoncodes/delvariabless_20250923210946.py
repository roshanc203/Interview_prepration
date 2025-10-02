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
    