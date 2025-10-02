# what is Fibonacci series?
fib=[0,1]
n=int(input("Enter the number of terms:")) # number of terms input
for i in range(2,n): # loop starts from 2 as first two terms are already in the list
    next=fib[i-1]+fib[i-2] # sum of previous two terms
    fib.append(next)
print(fib)

