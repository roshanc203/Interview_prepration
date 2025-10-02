# Exception Handling -
# Exception is an event which will cause program termination .
# By using 
# try,exceppt,else

# Example-

print("this is starting point of program")
print("this is starting point of program")
print("this is starting point of program")
print("this is starting point of program")
print("this is starting point of program")

try:

    print(x)
except:

    print("this is end point of program")
    print("this is end point of program")
    print("this is end point of program")
    print("this is end point of program")
    print("this is end point of program")

print("-------------------------------------------")
# Example 2

print("this is starting point of program")
print("Program in progress")
try:
    print(10/5)
except ZeroDivisionError:   # exception with name  
    print("Expception occured..handeld")
print("Program Complteted")  
 

# Multiple Exception blocks - try, expect else ,finally
try:
    num1,num2=10,5
    result=num1/num2
    print("result is :",result)
except ZeroDivisionError: # when only exception occured
    print("Thrown error")

except SyntaxError:
    print("Syntax syntax error execption")


except:
    print("Expception occured..handeld")

else:
    print("No exception occured")  # when no exception

finally:
    print("alwyas execute")  # always expect



# Real example

def even_odd(num):
    if num<0:
        raise ValueError("only Integers are allowed")
    
    if num%2==0:
        print(f"{num} is Even Number")
    else: 
        print(f"{num} is odd Number")
 
a=int(input("Enter The number:"))

try :
    even_odd(a)
except ValueError:
    print("ValueError Occures..")
print("Close . bY")        