a=10
b=20

s="Hello"

print(type(a)) # int
print(type(b)) # int
print(type(s)) # str

print(a,b)

# Tuple unpacking
x, t, z = 56, 89, 'roshan'
print(x, t, z)
# Output: 56 89 roshan

# Multiple variable assignment
x=y=z=100
print(x,y,z)

e=100
print(type(x)) # int
f=100.5
print(type(x)) # float
e,f=f,e
print(e,f) # 100.5 100