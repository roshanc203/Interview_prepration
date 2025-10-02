fib=[0,1]
n=int(input("Enter the number of terms:"))
for i in range(2,n):
    next=fib[i-1]+fib[i-2]
    fib.append(next)
print(fib)
