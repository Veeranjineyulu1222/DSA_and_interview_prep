n=int(input("Enter a number to check if it is an Armstrong number: "))

def amstrong(n):
    sum=0
    temp=n

    while temp>0:
        digit=temp%10
        sum=sum+digit**3
        temp//=10

        if sum==n:
            return True
    return False
        
print(amstrong(n))


#To Reverse a number using loops

n=int(input("Enter a number to reverse it: "))
temp=n
rev=0
while temp>0:
    digit=temp%10
    rev=rev*10+digit
    temp=temp//10
    print(rev)