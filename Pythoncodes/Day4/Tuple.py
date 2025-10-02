# Tuple
# A tuple is a collection which is ordered and unchangeable. Allows duplicate members.
# Tuples are written with round brackets ().
# Tuple is Immutable
# Example of tuple :-
tuple1=(10,20,30,40,50)
print(tuple1)
print(type(tuple1))
print(len(tuple1))

tuple2=() # empty tuple
print(tuple2)
print(type(tuple2))
print(len(tuple2))

# How to access elements in a tuple
print(tuple1[0]) # 10
print(tuple1[1]) # 20
print(tuple1[2]) # 30
print(tuple1[3]) # 40
print(tuple1[4]) # 50

# Range of indexes
print(tuple1[0:3]) # (10, 20, 30)
print(tuple1[1:4]) # (20, 30, 40)
print(tuple1[2:5]) # (30, 40, 50)
print(tuple1[:-3]) # (10, 20)


# Change Elements in a tuple
# tuple1[0]=100 # TypeError: 'tuple' object does not support item
# print(tuple1) # (100, 20, 30, 40, 50)

# Add elements to a tuple
# tuple1.append(60) # AttributeError: 'tuple' object has no attribute '
# print(tuple1) # (100, 20, 30, 40, 50, 60)
# tuple1.insert(1,15) # AttributeError: 'tuple' object has no attribute 'insert'
# print(tuple1) # (100, 15, 20, 30, 40)


# Reading elements from a tuple
for i in tuple1:
    print(i)


# Check Items presnt or not in a tuple
if 20 in tuple1:
    print("20 is present in tuple")
if 100 not in tuple1:
    print("100 is not present in tuple")

#Copy a tuple
tuple3=tuple1
print(tuple3) # (10, 20, 30, 40, 50)
print(id(tuple1)) # memory address of tuple1
print(id(tuple3)) # memory address of tuple3 (same as tuple1)
# Both are same because tuple is immutable
# If tuple was mutable both id will be different
# tuple3+= (60,70) # This will create a new tuple and assign it to tuple3

