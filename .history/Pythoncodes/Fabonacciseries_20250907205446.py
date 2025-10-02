# what is Fibonacci series?
# Fibonacci series is a series where the next term is the sum of the previous two terms.
# The first two terms of the Fibonacci sequence is 0 followed by 1.


# fib=[0,1]
# n=int(input("Enter the number of terms:")) # number of terms input
# for i in range(2,n): # loop starts from 2 as first two terms are already in the list
#     next=fib[i-1]+fib[i-2] # sum of previous two terms
#     fib.append(next)
# print(fib)


a,b=0,1 # first two terms
n=int(input("Enter the number of terms:")) # number of terms input
print("Fibonacci series:")
for i in range(2,n):
    sum=a+b
    print(sum)
    a=b
    b=sum
# The above code will print the Fibonacci series up to n terms.

