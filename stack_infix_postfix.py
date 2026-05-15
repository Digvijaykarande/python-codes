def isNum(ch):                  #check if the ch is number or not.
    return ch.isalnum()

def priority(op):               #checking the operator priority.
    if op=='+' or op=='-':
        return 1
    if op=='*' or op=='/':
        return 2
    #if op=='^':
       # return 3
    return 0


#my stack
class myStack:
    
    def __init__(self):
        self.stack=[]
    
    def push(self,item):
        self.stack.append(item)
    
    def pop(self):
        if(len(self.stack)==0):
            print("Stack is empty..")
            return None
        else:
            return self.stack.pop()
    
    def size(self):
        return len(self.stack);
    
    def is_empty(self):
        if(len(self.stack)==0):
            return True;
        else:
            return False;
    
    def peek(self):
        return self.stack[-1]
    
    def show(self):
        if(len(self.stack)==0):
            print("Stack is empty");
        else:
            print(self.stack)


#converting the infix to postfix.
def infix_to_postfix(exp):
    stack=myStack()
    ans=""
    
    for ch in exp:
        if isNum(ch):
            ans+=ch 
        
        elif ch=="(":
            stack.push(ch)
        
        elif ch==")":
            while stack.is_empty()!=True and stack.peek()!="(":
                ans+=stack.pop()
            stack.pop()
        
        else:
            while(stack.is_empty()!=True and priority(ch)<=priority(stack.peek())):
                ans+=stack.pop()
            stack.push(ch)
        
    #pop remaining all operators 
    while stack.is_empty()!=True:
        ans+=stack.pop()       
            
    return ans


expresstion="A+B+C*D"
print(infix_to_postfix(expresstion))

