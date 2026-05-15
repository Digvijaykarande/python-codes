""""
LinkedList

"""
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None
    
    def append(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node
            return 
        
        temp=self.head
        while temp is not None:
            temp=temp.next
        temp.next=new_node
        
    def insert_at_begining(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node

    def search(self,value):
        temp=self.head
        while temp is not None:
            if temp.data == value:
               return True
            temp=temp.next
    
    def display(self):
        temp =self.head
        while temp is not None:
            print(temp.data,end="-->")
            temp=temp.next
        return False

l=LinkedList()
l.append(10)
l.append(20)
l.append(30)
# l.display()
l.insert_at_begining(00)
l.display()
print()
print(l.search(30))
