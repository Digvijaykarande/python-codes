"""
Assignment 13:

"""
import random
class Employee:
    currentId=1001
    
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

        self.eid = Employee.currentId
        Employee.currentId += 1 
    
    def setName(self,name):
        self.name=name
    
    def getName(self):
        return self.name
    
    
    def setSalary(self,salary):
        self.salary=salary
    
    def getSalary(self):
        return self.salary
    
    def show(self):
        print("Employee Name: ",self.name)
        print("Emp ID: ",self.eid)
        print("Employee salary",self.salary)
        

class Manager(Employee):
    def __init__(self, name, salary, allowance):
        super().__init__(name, salary)
        self.allowance = allowance

    # method overriding (polymorphism)
    def getSalary(self):
        return self.salary + self.allowance


e=Employee("digvijay",90000)
e2=Employee("rahul",90000)
e.show()
e2.show()

m1 = Manager("Aniket",80000, 20000)
m1.show()
print("Manager Total Salary:", m1.getSalary())

        