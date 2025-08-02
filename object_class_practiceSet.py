# problem 1--- create class Programmer for storing information of few programer workingat microsoft

class Programmer:
    def getInfo(self,name,doj,profile):
        self.name=name
        self.doj=doj
        self.profile=profile
        print(f"name:{self.name}\ndoj:{self.doj}\nprofile:{self.profile}")
 
    @staticmethod
    def company():
        print("Microsoft")

sita=Programmer()
sita.getInfo("sita","10-02-2010","software developer")
sita.company()
ram=Programmer()
ram.getInfo("ram","10-04-2011","java developer")
ram.company()

# problem 2 class calculator finding squre cube, squre root

class Calculator:
    def __init__(self,n):
       self.n=n
    def square(self):
        print(f"the square is {self.n * self.n}")
    def cube(self):
        print(f"the cube is {self.n * self.n*self.n}")
    def squareroot(self):
        print(f"the squareroot is {self.n**1/2}") 

    @staticmethod
    def hello():
     print("hello there!")    
a=Calculator(4)
a.square()
a.cube()
a.squareroot() 
a.hello()
@staticmethod



#probelm ---3 dose it change the class attribute
class Demo:
    a=4

obj=Demo()
print(obj.a)#Prints the class attribute because instance attribute is not present
obj.a=0 #instance attribute is set  
print(obj.a)  #prints the instance attribute because instance attribute is present
#print(Demo.a) #prints the class attribute

#so answer is no we cant change the class attribute

#problem --4 add the static method and greet

# problem ---5 write class train which has book a ticket, get status and get fare information in indian ralaway
from random import randint
class Train:
    def __init__(slf,trainNo):
       slf.trainNo=trainNo
    def book(self,fro,to):
     print(f"Ticket is booked in train no:{self.trainNo} from {fro} to {to}")
    def getStatus(self):
     print(f"Ticket no:{self.trainNo} is running on time")
    def getFare(self,fro,to):        
     print(f"Ticket fare in train no:{self.trainNo} from {fro} to {to} is {randint(222,4444)}")


t=Train(12399)
t.book("Rampur","Delhi")
t.getStatus()
t.getFare("Rampur","Dehli")

# problem --6 can you change self parameterinside a class to something else (say harry,slf) 
# make changes in problem 5 