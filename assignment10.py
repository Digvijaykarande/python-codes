integers = []

def isnum(num):
    try:
        int(num) 
        return True
    except ValueError:
        return False


with open("myfile.txt", "r") as f:
    data = f.read().split()
    
    for num in data:
        if isnum(num):
            integers.append(int(num))  

print(integers)

if len(integers) > 0:
    print(sum(integers) / len(integers))
else:
    print("No integers found")