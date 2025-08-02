#walrus(:=) "assignment expression"----assign the value to variable as part of an expression python 3.8 onword introduse
#from module import myFun
from typing import List,Dict,Tuple,Union
if(n:= len([1,2,3,4,5]))>3:
    print(f"List is to long({n} elements,expected<=3)")

#Type defination in python(:)->

n: int =5
name :str="piya"   
def sum(a:int,b:int)->int:
    return a+b 
#List of integer
numbers:List[int]=[1,2,3,4,5]

#Tuple 
person:Tuple[str,int]=("piya",28)

#dictonary
score:Dict[str,int]={"Alice":9, "bob":69}

#union type for variable that can hold the multiple types
identifier:Union [str,int]="ID234"

#Match case introduced in python in 3.10 witch similar like switch case

def http_status(status):
    match status:
        case 200:
            return "ok"
        case 400:
            return "not found"
        case 500:
            return "internal server error"
        case _:
            return "unknow status"
        
print(http_status(500))

#Merge Dictonary /update operator--------new operator | and |= allow the mergig and updating the dictonary

dict1={'a':1,'b':2}
dict2={'b':3,'c':4}
merged=dict1 |dict2
print(merged)

#you can use the multiple context manager in single with stament (with)
'''with (
    open("file.txt") as f1,
    open("file.txt")as f2
):'''
#Exception handling in python use try statemnet. code  that handleed the exception in except clause
#ZeroDivionError
#TypeError
try:
 a=int(input("hey, enter the numebr:")) 
 print(a) 
except ValueError as v:
    print("hello")
    print(v)
except Exception as e:
    print(e)
else:                 #this is executed only if the try was successful
    print("i am inside else")    
finally:              #executed regardless of error
    print("i am inside of finally")    
print("thank you")      


#program

a=int(input("Enter number 1:"))
b=int(input("Enter number 2:"))

if(b==0):
    raise ZeroDivisionError("hey our program is not meant to divide number by zero")
else:
    print(f"the division a/b is: {a/b}")


# try with else refer above program
#try with finally

#if __name__=='__main__in'  python evaluates to the name of the module in python from where where is program run
#global keyword


a=60  #global varible
def fun():
    global a
    a=90 #local variable
    print(a)

a=89
print(a)
fun()   

#enumarate
l=[3,434,53,535]
# index=0
# for item in l:
#     print(f"the item number at {index} is {item}")
#     index+=1

for index, item in enumerate(l):
     print(f"the item number at {index} is {item}")

#List comprehension---------------------
myList=[1,2,9,5,3,5]

# squaredList=[]
# for item in myList:
#     squaredList.append(item*item)
squaredList=[i*i for i in myList]  
print(squaredList)       
