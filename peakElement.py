# -*- coding: utf-8 -*-
"""
Created on Wed Jan 14 19:01:39 2026

@author: DELL
"""

def isPeak(i,mylist):
    if i==0 and mylist[i]>mylist[1]:
        return True;
    elif i==len(mylist)-1 and mylist[-1]>mylist[-2]:
        return True;
    elif mylist[i]>mylist[i-1] and mylist[i]>mylist[i+1]:
        return True;
    return False;

mylist=[11,3,34,7,55,9,33,22,11,45];
count=0;

for i in range(len(mylist)):
    if(isPeak(i, mylist)):
        count+=1;

print(count)