# jUMPING sTATEMENTS 
# break, continue, pass
# break statement
for i in range(1, 11):
    if i == 5:
        break
    print(i)
print("-----")


# continue statement
for i in range(1, 11):
    if i == 5:
        continue
    print(i)    
print("-----")


# pass statement
for i in range(1, 11):
    if i == 5:
        pass
    print(i)

print("-----")
# Example of using pass in a function
def my_function():
    pass  # Placeholder for future code
my_function()
print("Function executed")
print("-----")
