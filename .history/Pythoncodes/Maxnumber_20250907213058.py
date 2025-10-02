number=int(input("Enter the number of elements you want in the list:"))
numberlist=[]
for i in range(number):
    element=int(input("Enter element {}:".format(i+1)))
    numberlist.append(element)
maxnumber=numberlist[0]
for i in numberlist:
    if i>maxnumber:
        maxnumber=i
print("The maximum number in the list is:",maxnumber)

list=[56,89.78,45,23.5,78,90]
print("The maximum number in the list is:",max(list))
