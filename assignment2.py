# -*- coding: utf-8 -*-
"""
Created on Tue Jan 13 07:28:31 2026

@author: DELL
"""
n=input("Enter number to check if it is prime or not :")
n=int(n)

def isPrime(n):
    
    for i in range(2,n):
        if(n%i==0):
            return False
    return True

print(isPrime(n))