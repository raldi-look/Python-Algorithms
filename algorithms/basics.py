def digit_sum(number):
    total=0
    n=abs(number)
    while n:
        total+=n%10;n//=10
    return total

def to_binary(number):
    if number<0: return "-"+to_binary(-number)
    if number==0:return "0"
    digits=[]
    while number:
        digits.append(str(number%2));number//=2
    return "".join(reversed(digits))

def vowel_count(text):
    return sum(ch.lower() in "aeiou" for ch in text)

def max_index(values):
    if not values: raise ValueError("empty list")
    return max(range(len(values)),key=values.__getitem__)
