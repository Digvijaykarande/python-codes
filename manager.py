"""
Design a class employee with suitable properties.
- employee  id
- Name 
- Salary
Add necessry methos to use this class.
Here every employee should have unique id make use of class variable and method to get employee id. 
Make sure that every employee get it different.

Inherit a class manager from employee  with one extra property allowance as extra to be paid to him/her.
 Override a get salary method to manager which returns salary + allowance. 

Make instances of employee and use to invoke various method to access data or update it.

Also test how polymorphism works by creating manager.
"""
import random

class employee:
    
    def __init__():
        pass 
    
    def __init__(self,name,salary):
        self.id=employee.generateId()
        self.name=name;
        self.salary=salary;
    
    #Generate ID
    def generateId():
        year="2026"
        num=""
        for i in range(1,7):
            num+=str(random.randint(1,10))
        return year+num
 
        
    #setname
    def setName(self,name):
        self.name=name
        
    #getname
    def getName(self):
        return self.name
    
    #setsalary
    def setSalary(self,salary):
        self.salary=salary
    
    #getSalary
    def getSalary(self):
        return self.salary
    
    def display(self):
        print("ID: ",self.id)
        print("Name: ",self.name);
        print("Salary :",self.salary);


class manager(employee):
    super().__init__(self,name,salarary,allownce)
        

name="digvijay karande"
salary=90000

e1=employee(name, salary)
e1.display()