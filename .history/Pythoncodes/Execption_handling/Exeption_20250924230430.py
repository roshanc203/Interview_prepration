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
num1,num2=10,0
result=num1/num2
print("result is :",result)

 