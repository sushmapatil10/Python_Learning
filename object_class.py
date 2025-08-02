class Employee:
    language="python" #this is a class attribute
    saalry=120000

piya=Employee()
piya.name="piya patil" # this is an object/instance attribute
print(piya.name, piya.language,piya.saalry)

sita=Employee()
sita.name="sita pokale"
print(sita.name,sita.language,sita.saalry)

#here name is object attribute and salary and laguage are class attribute as 
# they directectly belongs to class  



# instance attribute ,take prefernce over class attribute during assignment and retrival

class Employee1:
    language="python" #this is a class attribute
    saalry=120000

piya=Employee1()
piya.language="java script" # this is an object/instance attribute
print(piya.language,piya.saalry)

# self parameter  --self refers to instance of the class.it is automatically passed with the function calll from an object

class Employee:
    language="C#" #this is a class attribute
    salary=120000
    def getInfo(self):
        print(f"the laguage is {self.language}.the salary is {self.salary}")

    def greet(self):
        print("good morning")
piya=Employee()
piya.name="piya patil" # this is an object/instance attribute
print(piya.name, piya.language,piya.salary)
piya.getInfo()
piya.greet()
#Employee.getInfo(piya)  for this purpose we use self attribute

#Static method
@staticmethod  #decorator to mark as a static method, no need to pass self arg
def greet():
        print("good morning piya")
greet()


#----init---() is special method which is first runas soon as teh object created 
# -- init--() method also known as constructor 
# it takes the self argument also take futher argument
 
class Person:
     name="sana"
     city="pune"

     def __init__(self,name,city):#dunder method which is automatically called 
          
          self.name=name
          self.city=city
          print("i am creating an object")
     def get(self):
          print(f"name:{self.name} city:{self.city}")
shital=Person("sushma",250000)
shital.date_of_birth="10-june-1996"
shital.get()               
print(shital.date_of_birth)