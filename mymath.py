def factorial(n):
    if(n==0):
        fact=1
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact


def is_prime(n):
    if n>1:
        return "not prime number"
    for i in range(2,n):
        if n%i==0:
            return "not prime number"

    return "prime number"


def reverse_number(n):
    rev=0
    while(n>0):
        dig=n%10
        rev=rev*10+dig
        n=n//10
    return rev            