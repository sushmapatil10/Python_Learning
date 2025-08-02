# inheritance is a away of creating a new class from an existing class.

# three types single, multiple, multilevel inheritance

class Employee:    #base class
    company="infosys"
    name="sushma"
    def show(self):
     print(f"the name of emolyee{self.name}")

class Coder :
   laguage="python"
   def printlaguage(self):
      print(f"this is laguage she is use{self.laguage}")    

class Progarmmer(Employee,Coder):      #derived class 
   company="dell"
   profile="software developer"
   def showProfile(self):
      print(f"profile name:{self.profile}")
a= Employee()
b=Progarmmer()   
b.show()
b.printlaguage()
b.showProfile()
print(a.company,b.company)     


# multilevel inheritance example



class Employee:
   def __init__(self):
      print("constructor of employee")
   a=1
class Programmer(Employee):
   def __init__(self):
      print("constructor of progrmmer")
   b=2
 
class Manager(Programmer):  
   def __init__(self):
      super().__init__()
      print("constructor of manager")
   c=3

o=Employee()
print(o.a) # prints the a attribute
#print(o.b) # throw the error because there is no 'b'attribute in  employee class

o=Programmer()
print(o.a,o.b)

o=Manager()
print(o.a,o.b,o.c)

#super() Method is used to access the methods of super class in the derived class


# class method -----access class in the method we use classmethod()

class Employee:
   a=1
   @classmethod          #decorator  used for class attribute
   def show(cls):
      print(f"the class attribute of a is {cls.a}")

   @property
   def name(self):
      return f"{self.fname} {self.lname}"   
   @name.setter
   def name(self,value):
      self.fname=value.split(" ")[0]
      self.lname=value.split(" ")[1]
      
o=Employee()
o.a=45
o.name="sushma patil"
print(o.fname,o.lname)
o.show()    

# Property Decorators

# operator overloading
#operators in python can be overloaded using dunder method __add__
#__sub__, __mul__,__truediv__,__floordiv__
#str__()  str(obj),__len__

class Number:
     def __init__(self,n):
        self.n=n
     def __add__(self,num):
        return self.n+num.n
n=Number(1) 
m=Number(2)

print(n+m)