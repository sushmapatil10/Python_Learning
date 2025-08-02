#problem 2
name=input("Enter name:")
marks=int(input("Enter marks:"))
phone=int(input("phone number:"))
s="the name of the student is {},his marks are {} and phone number is {}".format(name,marks,phone)
print(s)

#multiplication table of 7 covert it to vertical string of same numbers List comrehension

table=[str(7*i) for i in range(1,11)]
s="\n".join(table)
print(s)

#problem 4-- filter the list divisioble by 5
def divisible5(n):
    if(n%5==0):
     return True
    return False
a=[2,3,4,5,66,77,88,55,100]
f=list(filter(divisible5,a))
print(f)

#problem 5  maximum number of the number using reduce
from functools import reduce
l=[22,33,44,55,23,454,66,33,11]

def greater(a,b):
   if(a>b):
      return a
   return b
print(reduce(greater,l))

#pip freeze >requriments.txt
#virtualenv piyaenv

# flask used for create website and api basic python server
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"
app.run()