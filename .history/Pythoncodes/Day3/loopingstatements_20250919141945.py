# range
for i in range(5):
    print(i)
print("-----")
for i in range(1, 6):
    print(i)
print("-----")
for i in range(1, 11, 2):
    print(i)
print("-----")
for i in range(10, 0, -1):
    print(i)
print("-----")

# sum of first n natural numbers
n = int(input("Enter a positive integer: "))
sum_n = 0
for i in range(1, n + 1):
    sum_n += i
print(f"The sum of the first {n} natural numbers is: {sum_n}")
print("-----")

# factorial of a number
num = int(input("Enter a positive integer: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i  
print(f"The factorial of {num} is: {factorial}")
print("-----")
# multiplication table
num = int(input("Enter a number to display its multiplication table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
print("-----")
# Fibonacci series

a, b = 0, 1
terms = int(input("Enter the number of terms for Fibonacci series: "))
print("Fibonacci series:")
for i in range(terms):
    