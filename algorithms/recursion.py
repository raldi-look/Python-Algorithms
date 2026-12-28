def factorial(n):
    if n<0:raise ValueError("nonnegative integer required")
    return 1 if n<=1 else n*factorial(n-1)

def power(base,exponent):
    if exponent<0:return 1/power(base,-exponent)
    if exponent==0:return 1
    half=power(base,exponent//2)
    return half*half*(base if exponent%2 else 1)

def recursive_digit_sum(n):
    n=abs(n)
    return n if n<10 else n%10+recursive_digit_sum(n//10)
