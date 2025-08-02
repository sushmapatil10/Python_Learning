# (1)print the multiplication table of given number

'''n=int(input("Enter number:"))

for i in range(1,11):
    print(f"{n}*{i}={n*i}")

#(2)greet the name start from S in list

list=["shital","sushma","piya","nikita"]

for name in list:
    if(name.startswith("s")):
        print(f"hello {name}")


#(3) attempt problem 1 using while loop

n=int(input("Enter number:"))

i=1
while(i<11):
    print(f"{n}*{i}={n*i}")
    i+=1


#(4)given number prime or not

n=int(input("Enter number:"))

for i in range(2,n):
    if(n%i==0):
        print("Number is not prime number")
        break
else:
        print("Number is prime")'''



# sum of the first n natural number using while number
n=int(input("Enter number:"))
i=1
sum=0
while(i<=n):
     sum+=i
     i+=1
print(sum)


# (6)factorial of given number using for loop

n=int(input("Enter number:"))
product=1
for i in range(1,n+1):
     product=product*i

print(f"factorial of {n} is {product}")     

# (7) print the star pattern
'''
    *
   ***
  *****

'''
n=int(input("Enter the number:"))
for i in range(1,n+1):
     print(" "* (n-i),end="")
     print("*"* (2*i-1), end="")
     print("")

#(8)  print the star pattern    
'''
    *
    ***
    ****

'''
n=int(input("Enter number:"))
for i in range(1,n+1):
      print("*"* i, end="")
      print("")

'''
    ***
    * *
    ***

'''      
n=int(input("Enter number:"))
for i in range(1,n+1):
    if(i==1 or i==n):
      print("*"* n, end="")
    else: 
      print("*",end="")
      print(" "* (n-2), end="")
      print("*",end="")
    print("")

#(10)  print the multiplication table of given number reverse order
#
n=int(input("Enter number:"))
for i in range(1,11):
    print(f"{n}*{11-i}={n*(11-i)}")    