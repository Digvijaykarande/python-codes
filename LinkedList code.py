# -*- coding: utf-8 -*-
"""
Created on Wed May 13 19:19:42 2026

@author: Digvijay

LinkedList

"""

"create a linkedlist and perform all the LL operations.."

class Node:
    def __init__(self,data):
        self.data=data;
        self.next=None;
        
class LL:
    def __init__(self):
        self.head=None;
    
    def insert_at_beginning(self,data):
        new_node=Node(data);
        new_node.next=self.head;
        self.head=new_node;
    
    def print_last(self):
        curr=self.head;
        while(curr.next!=None):
            curr=curr.next;
        print(curr.data)
    
    def insert_at_last(self,data):
        new_node=Node(data);
        curr=self.head;
        while(curr.next!=None):
            curr=curr.next;
        curr.next=new_node;
    
    def insert_at_between(self,index,data):
        new_node=Node(data);
        curr=self.head;
        
        for i in range(index-1):
            if curr is None:
                print("invalid index");
            curr=curr.next;
        new_node.next=curr.next;
        curr.next=new_node
    
    
    def delete_head(self):
        if(self.head==None):
            print("list is empty");
        else:
           self.head=self.head.next;
           
    
    def delete_end(self):
        curr=self.head;
        while(curr.next.next):
            curr=curr.next;
        curr.next=None;
    
    def delete_between(self,index):
        if index==0:
            self.head=self.head.next;
            return 
        
        curr=self.head;
        for i in range (index-1):
            if curr is None:
                print("invalid index");
            curr=curr.next;
        curr.next=curr.next.next;
        
    def display(self):
        curr=self.head;
        while(curr!= None):
            print(curr.data,end="-->")
            curr=curr.next;
        print("None")
        
    def reverse(self):
        prev=None;
        curr=self.head;
        
        while curr!=None:
            next_node=curr.next;
            curr.next=prev
            prev=curr
            curr=next_node
        self.head=prev
            
        
        
ll=LL()
ll.insert_at_beginning(10);
ll.insert_at_beginning(20);
ll.insert_at_beginning(30);
ll.display()

ll.print_last()

ll.insert_at_last(99);
ll.display()

ll.insert_at_between(1,88)

ll.display()

ll.delete_head()
ll.display()

ll.delete_end()
ll.display()

ll.delete_between(0)
ll.display()

ll.reverse()
ll.display()