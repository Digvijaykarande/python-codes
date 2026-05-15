# -*- coding: utf-8 -*-
"""
Created on Fri May 15 17:57:08 2026

@author: Digvijay
"""

stack=[]
expression="*+234"

for ch in reversed(expression):
    if ch.isdigit():
        stack.append(int(ch));
    
    else:
        b=stack.pop();
        a=stack.pop();
        
        if ch =="+":
            stack.append(a+b);
            
        elif ch=="-":
            stack.append(a-b);
            
        elif ch=="*":
            stack.append(a*b);
            
        elif ch=="/":
            stack.append(a/b);

print("Result=",stack.pop());