# -*- coding: utf-8 -*-
"""
Created on Fri May 15 17:41:41 2026

@author: Digvijay

POSTFIX EVALUATION
"""

stack=[]
expression="23+4*"

for ch in expression:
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

