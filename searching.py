# -*- coding: utf-8 -*-
"""
Created on Wed May 13 18:45:14 2026

@author: Digvijay

SEARCHING

"""

#linear search
def linear_search(arr,key):
    for i in range (len(arr)):
        if arr[i]==key:
            return i+1
    return -1;

arr=[2,3,5,1,6,7]
key=5
print("element is present at : ",linear_search(arr, key),"position")


#binary search

def binary_search(arr,key):
    s=0;
    e=len(arr)-1;
    
    while s<=e:
        mid =(s+e)//2
        
        if arr[mid]==key:
            return mid;
        
        elif arr[mid]<key:
            s=mid-1;
            
        else:
            e=mid+1;
    return -1;

arr=[2,3,5,1,6,7]
key=5
print("element is present at : ",binary_search(arr, key),"position")