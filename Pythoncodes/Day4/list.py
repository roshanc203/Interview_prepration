# List
# A list is a collection which is ordered and changeable. Allows duplicate members.
# Lists are written with square brackets[].
# List is Mutable
# Example of list :-

list1=[10,20,30,40,50]
print(list1)
print(type(list1))
print(len(list1))

list2=[] # empty list
print(list2)
print(type(list2))
print(len(list2))


# How to access elements in a list
print(list1[0]) # 10
print(list1[1]) # 20
print(list1[2]) # 30
print(list1[3]) # 40
print(list1[4]) # 50

# Range of indexes
print(list1[0:3]) # [10, 20, 30]
print(list1[1:4]) # [20, 30, 40]
print(list1[2:5]) # [30, 40, 50]
print(list1[:-3]) # [10, 20]


# Change Elements in a list
list1[0]=100
print(list1) # [100, 20, 30, 40, 50]

# Add elements to a list
list1.append(60)
print(list1) # [100, 20, 30, 40, 50, 60]
list1.insert(1,15)
print(list1) # [100, 15, 20, 30, 40]
list1.extend([70,80,90])
print(list1) # [100, 15, 20, 30, 40, 70, 80, 90]
list1+= [110,120]
print(list1) # [100, 15, 20, 30, 40, 70, 80, 90, 110, 120]
list1*=2
print(list1) # [100, 15, 20, 30, 40, 70, 80, 90, 110, 120, 100, 15, 20, 30, 40, 70, 80, 90, 110, 120]


# Remove elements from a list 
list1.remove(15)
print(list1) # [100, 20, 30, 40, 70, 80, 90, 110, 120, 100, 15, 20, 30, 40, 70, 80, 90, 110, 120]
list1.pop() # removes last element
print(list1) # [100, 20, 30, 40, 70], 80, 90, 110, 120, 100, 15, 20, 30, 40, 70, 80, 90, 110]
list1.pop(0) # removes element at index 0
print(list1) # [20, 30, 40, 70]
list1.clear() # removes all elements
print(list1) # []
list1=[100, 15, 20, 30, 40, 70, 80, 90, 110, 120]
print(list1) # [100, 15, 20, 30, 40, 70, 80, 90, 110, 120]

# sorts the list
list1.sort() 
print(list1) # [15, 20, 30, 40, 70, 80, 90, 100, 110, 120]

# Reveses the list
list1.reverse()
print(list1) # [120, 110, 100, 90, 80, 70, 40, 30, 20, 15]

# Copy a list
list2=list1.copy()
print(list2) # [120, 110, 100, 90, 80, 70, 40, 30, 20, 15]
STR2="Hello World Welcome to Python"
print(len(STR2.split())) # 5
print(STR2.split()) # ['Hello', 'World', 'Welcome', 'to', 'Python']


# Using Loop statement in list

list1=[100, 15, 20, 30, 40, 70, 80, 90, 110, 120]
list2=["Roshan", "Rohan", "Sohan", "Mohan"]

for i in list2:
    list1.append(i)
print(list1) # [100, 15, 20, 30, 40, 70, 80, 90, 110, 120, 'Roshan', 'Rohan', 'Sohan', 'Mohan']


# List Programs in interview

# Find largest number in a list
list1=[100, 15, 20, 30, 40, 70]
largest=list1[0]
for i in list1:
    if i>largest:
        largest=i
print("Largest number in a list:",largest) # 100
# Find smallest number in a list
smallest=list1[0]
for i in list1:
    if i<smallest:
        smallest=i
print("Smallest number in a list:",smallest) # 15

# Find second largest number in a list
list1=[100, 15, 20, 30, 40, 70]
list1.sort()
print("Second largest number in a list:",list1[-2]) # 70
# Find second smallest number in a list
print("Second smallest number in a list:",list1[1]) # 20


# Find sum of all numbers in a list
sum=0
for i in list1:
    sum+=i
print("Sum of all numbers in a list:",sum) # 275

# Find average of all numbers in a list
print("Average of all numbers in a list:",sum/len(list1)) # 55.0
# Find even numbers in a list
even=[]
for i in list1:
    if i%2==0:
        even.append(i)
print("Even numbers in a list:",even) # [100, 20, 30, 40, 70]
# Find odd numbers in a list
odd=[]
for i in list1:
    if i%2!=0:
        odd.append(i)
print("Odd numbers in a list:",odd) # [15]

# Find prime numbers in a list
prime=[]
for i in list1:
    if i>1:
        for j in range(2,i):
            if i%j==0:
                break
        else:
            prime.append(i)
print("Prime numbers in a list:",prime) # [100, 15, 20, 30, 40, 70]
# Find duplicate numbers in a list
list1=[100, 15, 20, 30, 40, 70, 15, 20]
duplicate=[]
for i in list1:
    if list1.count(i)>1 and i not in duplicate:
        duplicate.append(i)
print("Duplicate numbers in a list:",duplicate) # [15, 20]
# Find common numbers in two lists
list1=[100, 15, 20, 30, 40, 70]
list2=[15, 20, 50, 60, 70]
common=[]
for i in list1:
    if i in list2:
        common.append(i)
print("Common numbers in two lists:",common) # [15, 20, 70]

# Find unique numbers in a list
unique=[]
for i in list1:
    if list1.count(i)==1:
        unique.append(i)
print("Unique numbers in a list:",unique) # [100, 30, 40]
# Find the occurrence of each number in a list
list1=[100, 15, 20, 30, 40, 70, 15, 20]
num_count={}
for i in list1:
    if i in num_count:
        num_count[i]+=1
    else:
        num_count[i]=1
print("The occurrence of each number in a list is:",num_count) # {100: 1, 15: 2, 20: 2, 30: 1, 40: 1, 70: 1}
# Sort a list in ascending order
list1.sort()
print("List in ascending order:",list1) # [15, 15, 20, 20, 30, 40, 70, 100]
# Sort a list in descending order
list1.sort(reverse=True)
print("List in descending order:",list1) # [100, 70, 40, 30, 20, 20, 15, 15]
# Reverse a list
list1.reverse()
print("Reversed list:",list1) # [15, 15, 20, 20, 30, 40, 70, 100]

# Merge two lists
list1=[100, 15, 20, 30, 40, 70]
list2=[15, 20, 50, 60, 70]
list1.extend(list2)
print("Merged list:",list1) # [100, 15, 20, 30, 40, 70, 15, 20, 50, 60, 70]



