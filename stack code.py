# -*- coding: utf-8 -*-
"""
Created on Wed May 13 18:51:49 2026

@author: Digvijay

STACK

"""
class MyStack:
    def __init__(self):
        self.stack=[]
        
    def push(self,item):
        self.stack.append(item);
        
    def pop(self):
        if len(self.stack)==0:
            print('stack is empty..')
        else:
            self.stack.pop()
            
    def peek(self):
        if len(self.stack)==0:
            print('stack is empty...')
        else:
            print(self.stack[-1])
    def display(self):
        print(self.stack)
            
s=MyStack()
s.push(10)
s.push(20)
s.display()
s.peek()
s.pop()
s.display()
        
        
