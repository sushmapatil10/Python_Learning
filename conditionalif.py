
#find the greatest number
'''a=int(input("Enter number1:"))
b=int(input("Enter number2:"))
c=int(input("Enter number3:"))
d=int(input("Enter number4:"))

if(a>b and a>c and a>d):
    print("greatest number is a",a)
elif(b>a and b>c and c>d):
    print("greatest number is b",b)
elif(c>a and c>b and c>d):
    print("greatest numbver is c",c)
elif(d>a and d>b and d>c):
    print("greastest number is d",d)'''

#problem2-get student persecentage konw th pass or fail 
'''marks1=int(input("Enter Marks1:"))
marks2=int(input("Enter Marks2:"))
marks3=int(input("Enter marks3:"))

#check the total percentage
total_percentage=(100*(marks1+marks2+marks3))/300

if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
 print("You are pass",total_percentage)
else:
   print("You are fail",total_percentage) '''


#problem-3  defining spam comments 

'''p1="Make a lot of money"
p2="buy now"
p3="Subscribe this"
p4="click this"

message=input("Ente your comment:")

if((p1 in message) or (p2 in message) or (p3 in message) or(p4 in message)):
  print("this comment is a spam")

else:
  print("this comment is not spam") '''


#problem -4 given username contain less than 10 character or not
'''username=input("Enter username:")
if(len(username)<10):
  print("your username less tha 10 character ")

else:
  print("your username contains more than or equal to 10 charater ") '''

#problem- 5 find the given name present in list or not
'''list=["piya","shital","anu","nikita"]
name=input("Enter your name:")

if(name in list):
    print("your name is in list")
else:
    print("your name is not in list") '''

#problem-6 calculate the grade of the student from his marks from folling scheme

'''marks=int(input("Enter the marks:"))

if(marks<=100 and marks>=90):
    grade="Ex"
elif(marks<=90 and marks>=80):
    grade="A"
elif(marks<=80 and marks>=70):
    grade="B"
elif(marks<=70 and marks>=60):
    grade="C"
elif(marks<=60 and marks>=50):
    grade="D"
elif(marks<50):
    grade="F"

print("Your grade is:", grade)   '''

#problem -7 post is talking about "piya" or not

post=input("Enter the post:")
if("piya".lower() in post.lower()):
    print("this post talking about piya")
else:
    print("this post is not talking about piya")    
