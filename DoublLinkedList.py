class Node:
    def __init__(self, data):
        self.data = data
        self.prev=None
        self.next = None

class DoubleLinkedList:
    def __init__(self):
        self.head=None
        self.prev=None

    def insert_at_beginning(self,data):
        new_node=Node(data)
        new_node.next=self.head
        if self.head is not None:
            self.head.prev=new_node
        self.head=new_node

    def append(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node
            return
        
        temp=self.head
        while temp.next !=None:
            temp=temp.next
        temp.next=new_node
        new_node.prev=temp

    def search(self,value):
        temp=self.head
        while temp !=None:
            if temp.data == value:
                return True
            temp=temp.next
            
    def display(self):
        temp=self.head
        while temp.next !=None:
            print(temp.data,end="-->")
            temp=temp.next
        print("None")


dl=DoubleLinkedList()
dl.insert_at_beginning(30)
dl.insert_at_beginning(50)
dl.insert_at_beginning(60)
dl.append(30)
dl.append(40)
dl.append(50)
dl.display()
print(dl.search(50))