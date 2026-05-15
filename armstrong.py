num=input("enter the number to check armstrong")
num=int(num)

temp=num
count=0;
sum=0;

def digitCount(n):
    count=0;
    while(n>0):
        n//=10;
        count+=1;
    return count;

rev=0
dcount=digitCount(num);

while(temp>0):
    rem=temp%10;
    rev=rev+(rem**dcount);
    temp//=10;

if(rev==num):
    print("Armstrong");
else:
    print("Not Armstrong");