#problem -(1) find the greatest of three number using function

def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c
    
a=12
b=88
c=30

print(f"greatest number is {greatest(a,b,c)}")

#problem--2  print ceilsius to fahrniheit
def f_to_c(f):
   return 5*(f-32)/9 

f= int(input("Enter temrature in f:"))
c=f_to_c(f)
print(f"{round(c,2)} 0C")

#probelm --3 print() function how do prevent print the new line at the end

print("s")
print("a")
print("d", end="")
print("f", end="")

#problem --4 recursive number to find the sum of first natural number
'''
sum(1)=1
sum(2)=1+2
sum(3)=1+2+3
sum(n)=1+2+3+......+n-1+n
sum(n)=sum(n-1)+n
'''
def sum(n):
    if(n==1):
        return 1
    return sum(n-1)+n

print(sum(4))


#problem 5 pattern
'''
***
**
*
'''

def pattern(n):
    if(n==0):
        return 
    print("*" *n)
    pattern(n-1)

pattern(5)    

#probelm 6....convert inches to cms

def inch_to_cms(inch):
    return inch*2.54

n=int(input("Enter value in inches: "))
print(f"the corresponding  value in cmc is{inch_to_cms(n)}")

#probelm --7 remove word form the list strip it at the same time

def rem(l,word):
  n=[]
  for item in l:
    if not(item==word):
        n.append(item.strip(word))
  return n

l=["pi","siya","gita","piyu"]    
print(rem(l,"pi"))

# problem--8  write program to multiplication table of given number

def multiply(n):
    for i in range(1,11):
      print(f"{n}*{i}={n*i}")
multiply(22)      


f=open("sample.txt","w")
f.write(multiply(22))
f.close();