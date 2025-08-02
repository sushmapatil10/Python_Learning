# Create Virtual enviorment
# lamda
from functools import reduce
square =lambda x:x*x
print(square(8))

#join method 
l=["mango","banana","apple"]
result=", and, ".join(l)
print(result)

name=["piya","sita","ram"]
final="::".join(name)
print(final)

#format
a="{} is a good {}".format("piya","girl")
print(a)

# map filter reduce
l=[1,2,3,4,5,6]
square =lambda x:x*x
sqList=map(square,l)
print(list(sqList))

#filter example
def even(n):
    if(n%2==0):
        return True
    return False
onlyEven=filter(even,l)
print(list(onlyEven))

#reduce example
def sum(a,b):
    return a+b

mul=lambda x,y:x*y
print(reduce(sum,l))
print(reduce(mul,l))
