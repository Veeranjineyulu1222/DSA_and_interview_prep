#Checking prime or not using function
# Time complexity for this Algorithm is O(sqrt(n))
import math
def is_prime(n):

    count=0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n%i==0:
            count+=1

    if count>1:
        return False
    else:
        return True


print(is_prime(int(input("Enter a number to check if it is prime: "))))

#Checking prime or not using loop O(n)
n=int(input("Enter a number: "))
count=0
for i in range(1, n):
    if n%i==0:
        count+=1

if count>2:
    print(False)
else:
    print(True)

# Sieve of Eratosthenes to find all prime numbers up to n

n=int(input("Enter a number to find all prime numbers up to that number: "))

def sieve(n):
    prime=[True]*(n+1)#O(n)
    prime[0]=False
    prime[1]=False

    for i in range(2,int(math.sqrt(n)+1)):#O(sqrt(n))
        if prime[i]==True:
            for j in range(i*i,n+1,i):
                prime[j]=False


    return[i for i in range(n+1) if prime[i]==True]#O(n)

print(sieve(n))

'''The Sieve of Eratosthenes is an efficient algorithm used to find all prime numbers within a given range, from 1 to N. Its main importance is that it reduces the time required to identify prime numbers. Instead of checking each number individually for divisibility, it starts with the smallest prime number (2) and eliminates all its multiples because they cannot be prime. This process continues with the next unmarked number until √N is reached. The remaining unmarked numbers are prime.

This algorithm is particularly useful when we need to generate multiple prime numbers or perform repeated prime-checking operations. Compared to checking every number individually, the Sieve of Eratosthenes has a better time complexity of O(N log log N) and requires O(N) space. It is widely used in Data Structures and Algorithms, competitive programming, and number theory problems. It also serves as a foundation for advanced algorithms such as Segmented Sieve and Smallest Prime Factor (SPF).
Key Points to Remember for Revision
- Purpose: Find all prime numbers up to N.
- Technique: Repeatedly eliminate multiples of prime numbers.
- Starting point: 2 (smallest prime number).
- Stopping condition: √N.
- Time Complexity: O(N log log N).
- Space Complexity: O(N).
- Applications: Prime generation, multiple prime queries, prime factorization and competitive programming
'''