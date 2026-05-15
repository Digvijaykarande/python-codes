import random
def generatePRN():
    year="2026"
    num=""
    for i in range(1,7):
        num+=str(random.randint(1,10))
    return year+num
print(generatePRN())