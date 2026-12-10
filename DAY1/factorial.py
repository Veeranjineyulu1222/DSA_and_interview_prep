# Factorial using Iteration


val=input("Enter a number to calculate its factorial: ")
n=int(val)
fact=1
for i in range(n,0,-1): # (start,stop,step)
    fact=fact*i
print(fact)


# Factorial using Recursion
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)

print(factorial(int(input("Enter a number to calculate its factorial using recursion: "))))