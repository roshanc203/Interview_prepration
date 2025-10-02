a=input("Enter a string:")
Reverse = a[::-1] # slicing to reverse the string
print("The reversed string with slicing is:",Reverse)
# Another method to reverse a string
def reverse_string(s):
    str1 = ""
    for i in s:
        str1 = i + str1
    return str1
print("The reversed string without slicing is:",reverse_string(a))
# Another method to reverse a string
def reverse_string2(s):
    str1 = ""
    for i in range(len(s)-1, -1, -1):
        str1 += s[i]
    return str1
print("The reversed string without slicing is:",reverse_string2(a))
# Another method to reverse a string
def reverse_string3(s):
    str1 = list(s)
    str1.reverse()
    return ''.join(str1)
print("The reversed string without slicing is:",reverse_string3(a))
# Another method to reverse a string