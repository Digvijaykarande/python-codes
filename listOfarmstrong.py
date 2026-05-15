num=input("enter the last number : ")
num=int(num)

#armstrong logic
def digitCount(n):
    count=0;
    while(n>0):
        n//=10;
        count+=1;
    return count;

def result(n):
    temp=n;
    rev=0
    dcount=digitCount(n);


    while(temp>0):
        rem=temp%10;
        rev=rev+(rem**dcount);
        temp//=10;
    
    if rev==n :
        return True;
    else:
        return False;
    
    

#prime logic
def isPrime(n):
    for i in range (2,n):
        if(n%i==0):
            return False;
            break
    return True;


#output
armstrongList=[];
primeList=[];

for i in range (1,num):
    if (result(i)):
        armstrongList.append(i);
        
    if (isPrime(i)):
        primeList.append(i);
    

print(armstrongList);
print(primeList);
