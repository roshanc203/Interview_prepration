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
