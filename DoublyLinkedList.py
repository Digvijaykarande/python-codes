# -*- coding: utf-8 -*-
"""
Created on Fri May 15 16:59:57 2026

@author: Digvijay

DoublyLinkedList

"""
class Node:
    def __init__(self,data):
        self.data=data;
        self.next=None;
        self.prev=None;

class DLL:
    
    def __init__(self):
        self.head=None;
        
    def insert_beginning(self,data):
        new_node=Node(data);
        
        #if list is empty
        if self.head==None:
            self.head=new_node
            return
        
        new_node.next=self.head;
        self.head=new_node
        
        
    def insert_end(self,data):
        new_node=Node(data);
        
        #if list is empty
        if self.head==None:
            self.head=new_node
            return
        
        
        curr=self.head;
        while curr.next !=None:
            curr=curr.next;
        
        curr.next=new_node;
        new_node.prev=curr;
    
    
    def insert_on_index(self,index,data):
        new_node=Node(data);
        
        curr=self.head;
        
        for i in range(index-1):
            if curr is None:
                print("invalid index..")
                return
            curr=curr.next;
        new_node.next=curr.next;
        new_node.prev=curr;
        
        if curr.next!=None:
            curr.next.prev=new_node;
        curr.next=new_node
        
    def display(self):
        curr=self.head
        while curr!=None:
            print(curr.data,end="-->")
            curr=curr.next;
        print("None")
    
    def delte_last(self):
        curr=self.head;
        while curr.next!=None:
            curr=curr.next;
        curr.prev.next=None
    
    def delete_first(self):
        self.head=self.head.next;
        self.head.prev=None
        
    
    def delete_at_index(self,index):
        
        if self.head==None:
            print("list is empty..")
            return;
        
        if index==0:
            self.head=self.head.next;
            
            if self.head!=None:
                self.head.prev=None;
            return 
        
        
        curr=self.head;
        for i in range(index):
            if curr is None:
                print("invalid index");
                return
            curr=curr.next;
    
        if curr.next ==None:
            curr.prev.next=None;
            return;
            
        curr.prev.next=curr.next;
        curr.next.prev=curr.prev;
        
    def reverse(self):
        curr=self.head;
        temp=None;
        
        while curr!=None:
            curr.prev,curr.next=curr.next,curr.prev; #swap
            
            prev_node=curr
            curr=curr.prev
            
        self.head=prev_node
            
            
            
        
        
dll=DLL()
dll.insert_end(10);
dll.insert_end(20);
dll.insert_end(30);
dll.insert_beginning(00);

dll.display()

dll.insert_on_index(1,1)
dll.display()
dll.delte_last()
dll.display()

dll.delete_first()
dll.display()

dll.delete_at_index(1)
dll.display()

dll.reverse()
dll.display()