# Dictionary
# A dictionary is a collection of key-value pairs.
# It is unordered, changeable and does not allow duplicate keys.
# Dictionaries are written with curly brackets {} and key-value pairs are separated by commas.
# Dictionary is Mutable

# Example of dictionary :-
dict1={"name":"John","age":30,"city":"New York"}
print(dict1)
print(type(dict1))
print(len(dict1))

dict2={} # empty dictionary
print(dict2)
print(type(dict2))
print(len(dict2))

dict3=dict() # empty dictionary
print(dict3)
print(type(dict3))
print(len(dict3))

# How to access elements in a dictionary
print(dict1["name"]) # John
print(dict1["age"]) # 30
print(dict1["city"]) # New York

# print(dict1["country"]) # KeyError: 'country' (if key is not present)

# Accessing elements using get() method
print(dict1.get("name")) # John
print(dict1.get("country")) # None (if key is not present)

# Change Elements in a dictionary
dict1["age"]=31
print(dict1) # {'name': 'John', 'age': 31, 'city': 'New York'}

dict1["country"]="USA" # if key is not present it will add the key-value pair
print(dict1) # {'name': 'John', 'age': 31, 'city': 'New York', 'country': 'USA'}

# Read elements from a dictionary
for key in dict1:
    print(key, ":", dict1[key])
# or
for key, value in dict1.items():
    print(key, ":", value)

# Check Items presnt or not in a dictionary
if "name" in dict1:
    print("name is present in dictionary")
if "John" in dict1.values():
    print("John is present in dictionary values")


# Remove elements from a dictionary
dict1.pop("country") # removes key-value pair with key 'country'
print(dict1) # {'name': 'John', 'age': 31, 'city': 'New York'}

dict1.popitem() # removes the last inserted key-value pair
print(dict1) # {'name': 'John', 'age': 31}


