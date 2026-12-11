# here 1 st row 9 stars with 0 spaces means i=0 spaces and 2*(n-i-1)+1 stars
n=int(input("Enter n value: "))

for i in range(n):
    for j in range(i):
        print(" ", end="")
    for j in range(2*(n-i-1)+1):
        print("*", end="")
    print()