# -*- coding: utf-8 -*-
"""
SORTING 

Created on Wed May 13 18:25:14 2026

@author: Digvijay
"""

#bubble sort
def bubble_sort(arr):
    n=len(arr);
    for i in range(n):
        for j in range (i+1,n):
            if arr[i]>arr[j]:
                arr[i],arr[j]= arr[j],arr[i]
    
    return arr;

arr=[3,5,2,1,4]
print("bubble sort",bubble_sort(arr))


#insertion sort
def insertion_sort(arr):

    for i in range(1, len(arr)):

        j = i

        while j > 0 and arr[j] < arr[j - 1]:

            arr[j], arr[j - 1] = arr[j - 1], arr[j]

            j -= 1

    return arr

arr=[3,5,2,1,4]
print("insetion sort", insertion_sort(arr))


#selection sort
def selection_sort(arr):
    for i in range(len(arr)):
        min_index=i
        
        for j in range(i+1,len(arr)):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
        
    return arr

arr=[4,5,3,2,1]
print("selection sort", selection_sort(arr))