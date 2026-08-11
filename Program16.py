"""
Write a program to find the sum of digits of a
number using a while loop.
"""
n = int(input('Enter a number: '))
m = 0
th=n
while n > 0:
    rem=n%10
    m=m+rem
    n=int(n/10)
   # n //= 10       # remove last digit

print('Sum of',th,'is: ',m)
