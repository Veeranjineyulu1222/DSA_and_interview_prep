# in diamond i need to print 1(2*i+1) star in 1st row and 4 spaces(n-1) , 2nd row 3(2*i+1) stars 2 spaces(n-1-i) 
n=int(input("Enter n value: "))
for i in range(n):
    for j in range(n-1-i):
        print(" ", end="")
    for j in range(2*i+1):
        print("*", end="")
    print()
for i in range(n-1):
    for j in range(i+1):
        print(" ", end="")
    for j in range(2*(n-i-2)+1):
        print("*", end="")
    print()