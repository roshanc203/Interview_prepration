num=100
print(num)
print(type(num))
num1=10.5
print(num1)
print(type(num1))



# What is mutable and immutable in Python?
# Mutable: can be changed (list, dict, set)
# Immutable: cannot be changed (int, float, str, tuple)
str1="Hello"
print(str1)
print(type(str1))
str2='Hello'
print(str2)
print(type(str2))
str3='''Hello'''
print(str3)
print(type(str3))
print(len(str1))
print(id(str1))



#What is output + and * with string 
print(str1+str2) # Concatenation
print(str1*3) # Repetition


# Slicing in String

# Resverse a string
STR="Hello World"
print(STR[::-1])

# Slicing a string
print(STR[0:5]) # Hello

print(STR[6:11]) # World


# String Programs
# Count number of vowels in a string
STR1="Hello World"
count=0
for i in STR1:
    if i in 'aeiouAEIOU':
        count+=1
print("Number of vowels in a string:",count)

# Count number of consonants in a string
count1=0
for i in STR1:
    if i.isalpha() and i not in 'aeiouAEIOU':
        count1+=1
print("Number of consonants in a string:",count1) 

# Count number of words in a string
STR2="Hello World Welcome to Python"
print("Number of words in a string:",len(STR2.split()))

# Count number of characters in a string
print("Number of characters in a string:",len(STR2))


# Check if a string is palindrome or not
STR3="madam"
if STR3==STR3[::-1]:
    print(STR3,"is a palindrome")
else:
    print(STR3,"is not a palindrome")

# Check if a string is anagram or not
STR4="listen"
STR5="silent"
if sorted(STR4)==sorted(STR5):
    print(STR4,"and",STR5,"are anagrams")
else:
    print(STR4,"and",STR5,"are not anagrams")
    
# Find the largest word in a string
STR6="Hello World Welcome to Python Programming"
words=STR6.split()
largest=words[0]
for i in words:
    if len(i)>len(largest):
        largest=i
print("The largest word in the string is:",largest)
# Find the smallest word in a string
smallest=words[0]
for i in words:
    if len(i)<len(smallest):
        smallest=i
print("The smallest word in the string is:",smallest)

# Count the occurrence of each character in a string
STR7="Hello World"
char_count={}
for i in STR7:
    if i in char_count:
        char_count[i]+=1
    else:
        char_count[i]=1
print("The occurrence of each character in the string is:",char_count)
# Remove the duplicate characters in a string
STR8="Hello World"
result=""
for i in STR8:
    if i not in result:
        result+=i
print("The string after removing duplicate characters is:",result)
# Remove the special characters in a string
import re
STR9="Hello@ World# $Welcome% ^to& *Python( )Programming!"
result1=re.sub(r'[^a-zA-Z0-9 ]','',STR9)
print("The string after removing special characters is:",result1)
# Convert a string to uppercase
STR10="Hello World"
print("The string in uppercase is:",STR10.upper())
# Convert a string to lowercase
STR11="Hello World"
print("The string in lowercase is:",STR11.lower())
# Capitalize the first letter of each word in a string
STR12="hello world welcome to python programming"
print("The string after capitalizing the first letter of each word is:",STR12.title())



# seaching for substring in a string
STR13="Hello World Welcome to Python Programming"
print("Is 'World' present in the string?",'World' in STR13)
print("Is 'Java' present in the string?",'Java' in STR13)
print("Is 'Python' present in the string?",'Python' in STR13)
print("Is 'programming' present in the string?",'programming' in STR13) # case sensitive
print("Is 'Programming' present in the string?",'Programming' in STR13) # case sensitive
print("Is 'hello' present in the string?",'hello' in STR13) # case sensitive
print("Is 'Hello' present in the string?",'Hello' in STR13) #
print("Is 'Welcome' present in the string?",'Welcome' in STR13)
print("Is 'welcome' present in the string?",'welcome' in STR13) # case sensitive
print("Is 'to' present in the string?",'to' in STR13)
print("Is 'To' present in the string?",'To' in STR13) # case sensitive
print("Is ' ' (space) present in the string?",' ' in STR13)
print("Is '' (empty string) present in the string?",'' in STR13)
print("Is 'Python Programming' present in the string?",'Python Programming' in STR13)
print("Is 'Python  Programming' present in the string?",'Python  Programming' in STR13) # double space




# Converting string to list
STR14="Hello World Welcome to Python Programming"
list1=STR14.split()
print("The list after converting the string is:",list1)

# Converting list to string
list2=['Hello', 'World', 'Welcome', 'to', 'Python', 'Programming']
STR15=' '.join(list2)
print("The string after converting the list is:",STR15)

# Converting string to tuple
STR16="Hello World Welcome to Python Programming"
tuple1=tuple(STR16.split())
print("The tuple after converting the string is:",tuple1)
# Converting tuple to string
tuple2=('Hello', 'World', 'Welcome', 'to', 'Python', 'Programming')
STR17=' '.join(tuple2)
print("The string after converting the tuple is:",STR17)

# Converting string to set
STR18="Hello World Welcome to Python Programming"
set1=set(STR18.split())
print("The set after converting the string is:",set1) # unordered and unique elements
# Converting set to string
set2={'Hello', 'World', 'Welcome', 'to', 'Python', 'Programming'}
STR19=' '.join(set2)
print("The string after converting the set is:",STR19) # unordered elements
# Note: The order of words may vary in the output string as sets are unordered collections.



