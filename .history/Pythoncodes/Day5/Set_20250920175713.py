# Set
# A set is a collection which is unordered and unindexed. 
# No duplicate members.
# Sets are written with curly brackets {}.
# Set is Mutable

# Example of set :-
set1={10,20,30,40,50}
print(set1)
print(type(set1))
print(len(set1))

set2={} # This is not an empty set, it is a dictionary
print(set2)
print(type(set2))
print(len(set2))

set3=set() # This is an empty set
print(set3)
print(type(set3))
print(len(set3))

# How to access elements in a set
set_1={10,20,30,40,50}
for i in set_1:
    print(i)
# Note: We cannot access elements in a set by index because sets are unordered and unindexed

# Add elements to a set
set_1.add(60) # add using single element
print(set_1) # {10, 20, 30, 40, 50, 60}

set_1.update([70,80,90]) # add using multiple elements
print(set_1) # {70, 10, 80, 40, 90, 50, 20, 60, 30}


# Remove elements from a set
set_1.remove(10) # removes 10, if 10 is not present it
print(set_1) # {70, 80, 40, 90, 50, 20, 60, 30} # raises a KeyError


set_1.discard(20) # removes 20, if 20 is not present it does not raise an error
print(set_1) # {70, 80, 40, 90, 50, 60, 30} # does not raise an error


set_1.pop() # removes a random element 
print(set_1) # {80, 40, 90, 50, 60, 30} # removes a random element

set_1.clear() # removes all elements
print(set_1) # set() # empty set    

# joining two sets
set_A={1,2,3,4,5}
set_B={6,7,8,9,10}
set_C=set_A.union(set_B) # using union() method