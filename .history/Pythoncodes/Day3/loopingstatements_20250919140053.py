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