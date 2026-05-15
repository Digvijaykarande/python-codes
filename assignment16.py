# -*- coding: utf-8 -*-
"""
15.	Design and implement a Queue ADT to manage a collection of elements where the first element
 added is the first one removed. The implementation must support basic operations and handle 
 edge cases such as empty or full states. 
Required Operations (Functional Requirements)
Your implementation should include the following standard operations:
•	Enqueue(item): Add a new element to the back (rear) of the queue.
•	Dequeue(): Remove and return the element from the front of the queue.
•	Peek() / Front(): Return the front element without removing it.
•	IsEmpty(): Check if the queue contains any elements.
•	IsFull() (for array-based only): Check if the queue has reached its maximum capacity.
•	Size(): Return the total number of elements currently in the queue
"""

class MyQueue:
    def __init__(self, capacity):
        self.cap = capacity
        self.arr = [None] * capacity
        self.front = 0
        self.rear = -1
        self.count = 0

    # Enqueue
    def enqueue(self, val):
        if self.is_full():
            print("Queue is FULL")
            return
        
        self.rear = (self.rear + 1) % self.cap
        self.arr[self.rear] = val
        self.count += 1

    # Dequeue
    def dequeue(self):
        if self.is_empty():
            print("Queue is EMPTY")
            return None
        
        val = self.arr[self.front]
        self.arr[self.front] = None
        self.front = (self.front + 1) % self.cap
        self.count -= 1
        return val

    # Peek / Front
    def peek(self):
        if self.is_empty():
            return None
        return self.arr[self.front]

    # Check empty
    def is_empty(self):
        return self.count == 0

    # Check full
    def is_full(self):
        return self.count == self.cap

    # Size
    def size(self):
        return self.count

    # Show queue
    def show(self):
        if self.is_empty():
            print("Queue is EMPTY")
            return
        
        i = self.front
        for _ in range(self.count):
            print(self.arr[i], end=" ")
            i = (i + 1) % self.cap
        print()


q = MyQueue(4)

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.show()        

q.dequeue()
q.dequeue()

q.show()          

print("Front:", q.peek())
print("Size:", q.size())


