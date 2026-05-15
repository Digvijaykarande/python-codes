# -*- coding: utf-8 -*-
"""
16.	Design and implement a program to manage student data using a linked list. The program should provide
 the following functionalities via a menu-driven interface: 
•	Insert Record: Create a new student node (Roll Number, Name, Marks) and insert it into the list. 
•	Delete Record: Remove a student record from the list based on their roll number.
•	Search Record: Search for a student by their roll number and display their details.
•	Show Records: Traverse and display all student records currently in the list.
•	Exit: Exit the program.
•	Modify the code written to maintain a sorted order.
"""

class Node:
    def __init__(self,roll,name,marks):
        self.roll=roll
        self.name=name
        self.marks=marks
        self.next=None
        
class StudentLinkedList:
    def __init__(self):
        self.head=None
    
    def insert(self,roll,name,marks):
        new_node=Node(roll, name, marks)
        
        if(self.head is None or roll<self.head.roll):
            new_node.next=self.head
            self.head=new_node
            print("Record inserted")
            return
        
        temp=self.head
        while temp.next and temp.next.roll<roll:
            temp=temp.next
            
        new_node.next=temp.next
        temp.next=new_node
        print("Record inserted")
        
    
    def delete(self,roll):
        
        if self.head is None:
            print("list is empty")
            return 
        
        temp =self.head
        while temp.next:
            if temp.next.roll ==roll:
                temp.next=temp.next.next
                print('student deleted')
                return
            temp=temp.next
            
        print("record not found")
        
    def search (self,roll):
        temp=self.head
        while temp:
            if temp.roll==roll:
                print("student with ","Roll number :",temp.roll, " marks : ",temp.marks)
                return 
            temp=temp.next
        print("data not found ")
        
    
    def display(self):
        if self.head is None:
            print("No records found ")
            return
        temp=self.head
        print("\n student records")
        while temp:
            print("Roll: ",temp.roll,"Name: ",temp.name," Marks: ",temp.marks)
            temp=temp.next

def menu():
    sdata=StudentLinkedList()
    
    while True:
        print("\n--- Student Management ---")
        print("1. Insert Record")
        print("2. Delete Record")
        print("3. Search Record")
        print("4. Show Records")
        print("5. Exit")

        choice = int(input("Enter choice: "))
        
        if choice == 1:
            roll = int(input("Enter Roll Number: "))
            name = input("Enter Name: ")
            marks = float(input("Enter Marks: "))
            sdata.insert(roll, name, marks)

        elif choice == 2:
            roll = int(input("Enter Roll Number to delete: "))
            sdata.delete(roll)

        elif choice == 3:
            roll = int(input("Enter Roll Number to search: "))
            sdata.search(roll)

        elif choice == 4:
            sdata.display()

        elif choice == 5:
            print("Exiting...")
            break

        else:
            print("Invalid choice")
        
menu()
       