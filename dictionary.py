'''dictonary={"tum": "you",
           "billi":"cat",
           "madat":"help"}
           
name=input("Enter the word of you want meaning of: ")  
print(dictonary[name])'''

#display unique number using set
'''s=set()
a=(input("Enter number:"))
s.add(int(a))
a=(input("Enter number:"))
s.add(int(a))
a=(input("Enter number:"))
s.add(int(a))
a=(input("Enter number:"))
s.add(int(a))
a=(input("Enter number:"))
s.add(int(a))
print(s)'''

#In set we can have add string as 15 andn integer as 15
a=set()
a.add(15)
a.add("15")
print(a)

#find the lenght of set
'''s=set()
s.add(20)
s.add(20.0)
s.add("20")
print(len(s))'''

#what is type of s
s={}
print(type(s))

#create the dictionary

d={}
name=(input("Enter name:"))
lang=(input("Enter language:"))
d.update({name:lang})

name=(input("Enter name:"))
lang=(input("Enter language:"))
d.update({name:lang})

name=(input("Enter name:"))
lang=(input("Enter language:"))
d.update({name:lang})

name=(input("Enter name:"))
lang=(input("Enter language:"))
d.update({name:lang})


print(d)

value=d["piya"]
print(value)

value1=d["ram"]
print(value1)

for name,lang in d.items():
  if lang=="marathi":
   print("name with marathi:",name)
  

#can you change the value inside in list contened in set
#set having no indexing
#list can not entered in in set
# set requried all elements are immutable and hashble
#s={8,7,12,"harry",[1,2]}  #throw error
#insteated we put the 
s={7,8,"piya",(2,6)}
print(s)