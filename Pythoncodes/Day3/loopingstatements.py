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
for i in range(2,terms):
    sum=a+b
    a=b
    b=sum
    print(sum)
print("-----")

# prime number
num = int(input("Enter a positive integer: "))
if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if (num % i) == 0:
            print(f"{num} is not a prime number")
            break
    else:
        print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")
print("-----")
# nested loops
rows = int(input("Enter the number of rows: "))
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
print("-----")


    