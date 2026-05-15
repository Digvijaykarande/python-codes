
#Write a python Script to maintain list of n numbers;
#  make sure that it will contain only numbers. 
# If a number is integer and multiple of 10 then replace it with by adding 5 in it.
#  Display original and updated lists 

n=int(input("Enter the number of elements: "))
mylist=[]
for i in range(0,n):
    num = int(input("Enter the integer: "))
    mylist.append(num)
print(mylist)

for i in range(0,len(mylist)):
    if(mylist[i]%10==0):
        mylist[i]=mylist[i]+5
        
print(mylist)
