#Fibonacci series using recursion and iteration
def fibonacci(n):
    if n==0 :
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(int(input("Enter a number to calculate its fibonacci: "))))


n=input("Enter a number: ")
val=int(n)
a=0
b=1

for i in range(val):
    print(a, end=" ")
    a,b=b,a+b
print(a)