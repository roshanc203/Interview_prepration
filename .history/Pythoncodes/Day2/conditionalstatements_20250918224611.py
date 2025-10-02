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




# Odd or even 

Number=int(input("Enter The Number:"))
if Number>0:
    if Number%2==0:
      print(f'{Number} is a Positive Even Number')
    else:
        print(f'{Number} is a Positive Odd Number')
else:
    print(f'{Number} is Not a Positive Number')


#positive negative or zero
num=int(input("Enter The Number:"))
if num>0:
    print(f'{num} is a Positive Number')
elif num==0:
    print(f'{num} is Zero')
else:
    print(f'{num} is a Negative Number')

#largest of three numbers
a=int(input("Enter The First Number:"))
b=int(input("Enter The Second Number:"))
c=int(input("Enter The Third Number:"))
if a>=b and a>=c:
    print(f'{a} is the Largest Number')
elif b>=a and b>=c:
    print(f'{b} is the Largest Number')
else:
    print(f'{c} is the Largest Number')
    
# Check Vowel or Consonant