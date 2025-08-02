try:

 with open("1.txt","r") as f:
    print(f.read())
except Exception as e:
  print (e)

try:

 with open("2.txt","r") as f:
    print(f.read())
except Exception as e:
  print (e)

try:

 with open("3.txt","r") as f:
    print(f.read())
except Exception as e:
  print (e)  

print("thank you")


#2 problem-----use enumerate print 3rd 5th  and 7 element
l=[1,2,3,34,5,6,7]
for i,item in enumerate(l):
  if i==2 or i==4 or i==6:
    print(item)
#3 problem -------list compreshension multiplication table

n=int(input("Enter number:"))

table=[n*i for i in range(1,11)]
print(table)

#4 probelm zeroDivisionBy Error

try:
  a=int(input("Enter number a:"))
  b=int(input("Enter number b:"))
  print(a/b)
except ZeroDivisionError as v:
  print("Infinite")
#5 store above program in file


n=int(input("Enter number:"))

table=[n*i for i in range(1,11)]
with open("tables.txt","a") as f:
  f.write(f"Table of{n}: {str(table)}\n")
