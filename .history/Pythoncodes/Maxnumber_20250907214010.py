number=int(input("Enter the number of elements you want in the list:")) # number of elements input
numberlist=[] # empty list
for i in range(number): # loop to iterate through the range of number
    element=int(input("Enter element {}:".format(i+1))) # input element
    numberlist.append(element)# append element to the list
maxnumber=numberlist[0]
for i in numberlist:
    if i>maxnumber:
        maxnumber=i
print("The maximum number in the list is:",maxnumber)

minnumber=numberlist[0]
for i in numberlist:
    if i<minnumber:
        minnumber=i
print("The minimum number in the list is:",minnumber)

# or simply use the max() function
list=[56,89.78,45,23.5,78,90]
print("The maximum number in the list is:",max(list))
print("The minimum number in the list is:",min(list))

# The above code will find the maximum number in a list of numbers entered by the user.

list2=[23,45,67,89,12,90,34] # predefined list
max=list2[0] # assume the first number is the maximum
for i in list2: # iterate through the list
    if i>max: # compare each number with the current maximum
        max=i # if the number is greater than the current maximum, update the maximum
print("The maximum number in the list is:",max) 
