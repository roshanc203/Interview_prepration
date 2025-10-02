#1) Arithmetic Operators
a=10
b=3
print("a + b =", a + b)  # Addition
print("a - b =", a - b)  # Subtraction
print("a * b =", a * b)  # Multiplication
print("a / b =", a / b)  # Division
print("a % b =", a % b)  # Modulus
print("a ** b =", a ** b) # Exponentiation
print("a // b =", a // b) # Floor Division
print()
#2) Comparison Operators
x = 10
y = 20
print("x == y:", x == y)  # Equals
print("x != y:", x != y)  # Not Equals
print("x > y:", x > y)    # Greater Than
print("x < y:", x < y)    # Less Than
print("x >= y:", x >= y)  # Greater Than or Equal To
print("x <= y:", x <= y)  # Less Than or Equal To
print()
#3) Logical Operators
p = True
q = False
print("p and q:", p and q)  # Logical AND
print("p or q:", p or q)    # Logical OR
print("not p:", not p)       # Logical NOT
print()
#4) Assignment Operators
m = 5
m += 3  # Equivalent to m = m + 3
print("m after += 3:", m)
m -= 2  # Equivalent to m = m - 2
print("m after -= 2:", m)
m *= 4  # Equivalent to m = m * 4
print("m after *= 4:", m)
m /= 3  # Equivalent to m = m / 3
print("m after /= 3:", m)
m %= 5  # Equivalent to m = m % 5
print("m after %= 5:", m)

#5) Bitwise Operators
a = 60  # 60 = 0011 1100
b = 13  # 13 = 0000 1101
print("a & b =", a & b)  # AND
print("a | b =", a | b)  # OR
print("a ^ b =", a ^ b)  # XOR
print("~a =", ~a)        # NOT
print("a << 2 =", a << 2) # Left Shift
print("a >> 2 =", a >> 2) # Right Shift
print()
#6) Membership Operators
list1 = [1, 2, 3, 4, 5]
print("3 in list1:", 3 in list1)      # True
print("6 not in list1:", 6 not in list1) # True
print()
#7) Identity Operators
x = 10
y = 10
print("x is y:", x is y)       # True
print("x is not y:", x is not y) # False
print()
#8) Ternary Operator
age = 18
status = "Adult" if age >= 18 else "Minor"
print("Status:", status)
print()
#9) Operator Precedence
result = 10 + 5 * 2 ** 2 / 4 - 3
print("Result of 10 + 5 * 2 ** 2 / 4 - 3 =", result)
# Output: 10 + 5 * 4 / 4 - 3 = 12.0
print()
