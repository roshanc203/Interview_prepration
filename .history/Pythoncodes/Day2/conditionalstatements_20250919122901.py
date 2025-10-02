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


# Print Week number if provide weekname as input .
weekname=input("Enter The Week Name:")
if weekname=="Monday":
    print("1")
elif weekname=="Tuesday":
    print("2")
elif weekname=="Wednesday":
    print("3")
elif weekname=="Thursday":
    print("4")
elif weekname=="Friday":
    print("5")
elif weekname=="Saturday":
    print("6")
elif weekname=="Sunday":
    print("7")
else:
    print("Invalid Week Name")
         
# Check Vowel or Consonant
char = input("Enter a character: ")
if char in "aeiouAEIOU":
    print(f"{char} is a Vowel")
else:
    print(f"{char} is a Consonant")
    
# Check Leap Year
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a Leap Year")
else:
    print(f"{year} is not a Leap Year")


# Check Alphabet or Not
char = input("Enter a character: ")
if char.isalpha():
    print(f"{char} is an Alphabet")
else:
    print(f"{char} is not an Alphabet")

# Check Uppercase or Lowercase
char = input("Enter a character: ")
if char.isupper():
    print(f"{char} is an Uppercase letter")
elif char.islower():
    print(f"{char} is a Lowercase letter")

else:
    print(f"{char} is not an Alphabet")
    
# Check Divisibility by 5 and 11
num = int(input("Enter a number: "))
if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by both 5 and 11")
else:
    print(f"{num} is not divisible by both 5 and 11")

# Check Positive, Negative or Zero
num = int(input("Enter a number: "))
if num > 0:
    print(f"{num} is a Positive number")
elif num < 0:
    print(f"{num} is a Negative number")
else:
    print(f"{num} is Zero")

# Check Even or Odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is an Even number")
else:
    print(f"{num} is an Odd number")

