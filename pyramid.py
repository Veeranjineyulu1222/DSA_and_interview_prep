#n=5 i=0 need 1 star in first row
#n=4 i=1 need 3 star in second row
#n=3 i=2 need 5 star in third row
#n=2 i=3 need 7 star in fourth row
n=int(input("Enter n value: "))
for i in range(n):
    for j in range(n-i-1):
        print(" ", end="")
    for j in range(2*i+1):
            print("*", end="")
    print()