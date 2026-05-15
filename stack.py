class myStack:
    
    def __init__(self):
        self.stack=[]
    
    def push(self,item):
        self.stack.append(item)
    
    def pop(self):
        if(len(self.stack)==0):
            print("Stack is empty..")
        else:
            self.stack.pop()
    
    def size(self):
        return len(self.stack);
    
    def is_empty(self):
        if(len(self.stack)==0):
            return True;
        else:
            return False;
    
    def peek(self):
        print(self.stack[-1])
    
    def show(self):
        if(len(self.stack)==0):
            print("Stack is empty");
        else:
            print(self.stack)
    

s1= myStack();
s1.show()

s1.push(10)
s1.push(20)
s1.push(30)
s1.show()

s1.pop()
s1.show()

s1.peek()

print(s1.size())
print(s1.is_empty())
