# Conditional Statements
age = 18
if age <18:
    print("You are a minor.")
elif age == 18:
    print("You are just an adult.")
else:
    print("You are an adult.")
# Nested If
num = 10
if num > 0:
    if num % 2 == 0:
        print(f"{num} is a positive even number.")
    else:
        print(f"{num} is a positive odd number.")
else:
    print(f"{num} is not a positive number.")
# Short Hand If 
a = 5
b = 10
if a < b: print(f"{a} is less than {b}")


