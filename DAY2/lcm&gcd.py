def gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return a

print("GCD of two numbers : {}".format(gcd(int(input("Enter first number: ")), int(input("Enter second number: ")))))


def lcm(a,b):
    return abs(a*b)//gcd(a,b)

print("LCM of two numbers : {}".format(lcm(int(input("Enter first number: ")), int(input("Enter second number: ")))))