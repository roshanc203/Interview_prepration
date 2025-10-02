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
set1={10,20,30,40,50}
for i in set1:
    print(i)
# Note: We cannot access elements in a set by index because sets are unordered and unindexed