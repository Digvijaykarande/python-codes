# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 20:48:30 2026

@author: DELL
"""
""" prime numbers using list comprehension.
"""

n=int(input("Enter Last number"));

def isPrime(num):
    if num<2: return False;
    
    for i in range(2,num):
        if num%i==0:
            return False;
    return True;

primes = [i for i in range(1, n + 1) if isPrime(i)]
print(primes);