# -*- coding: utf-8 -*-
"""
Created on Fri May 15 18:31:37 2026

@author: Digvijay

Practice 
"""

"""
PRIME NUMBER 

def isPrime(num):
    if num<=1:
        return False;
    
    for i in range(2,num):
        if num%i==0:
            return False
    return True;
print(isPrime(13))

"""

"""count of unique digits"""

def digitCount(num):
    digits=set();
    while num!=0:
        digit=num%10;
        digits.add(digit);
        num//=10
    return len(digits)

print(digitCount(12342))