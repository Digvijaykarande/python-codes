# -*- coding: utf-8 -*-
"""
Created on Wed May 13 19:03:48 2026

@author: Digvijay

QUEUE

"""

class MyQueue:
    def __init__(self):
        self.queue=[]
        
    def enqueue(self,item):
        self.queue.append(item)
        
    def dequeue(self):
        self.queue.pop(0)
        
    def display(self):
        print(self.queue)

q=MyQueue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

q.dequeue()

q.display()