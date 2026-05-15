
import random;


class Student:
    
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    #set Name
    def set_name(self,name):
        self.name=name
    
    #get Name
    def get_name(self):
        return self.name
    
    #set Marks
    def set_marks(self,marks):
        self.marks=marks
    
    #get Marks
    def get_marks(self):
        return self.marks

    #Generate PRN
    def generatePRN():
        year="2026"
        num=""
        for i in range(1,7):
            num+=str(random.randint(1,10))
        return year+num

    PRN=generatePRN()    
        
    #Display details
    def display(self):
        print("Name : ",self.name)
        print("Marks : ",self.marks)
        print("PRN: ",self.PRN)
        


def getData():
    print("====================")
    name=input("Enter Student Name : ")
    marks=input("Enter the Marks : ")
    s1=Student(name,marks)
    s1.display()
    print("====================")


def updateData():
    print("==== Change Name ====")
    print("********************")
    name=input("Enter New Name :")
    marks=input("Enter new Marks : ")
    s1=Student(name,marks)
    s1.set_name(name)
    s1.set_marks(marks)
    s1.display()
    print("********************")

getData()
updateData()
