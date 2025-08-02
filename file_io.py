#read data from file

'''f=open("demo.txt")
data=f.read()
print(data)
f.close()

# write data to file

string="coding is my passion"
f=open("sample.txt","w")
f.write(string)
f.close();
'''

# function readline

f=open("file.txt")
#lines=f.readlines()
#print(lines,type(lines))

'''line1=f.readline()
print(line1,type(line1))

line2=f.readline()
print(line2,type(line2))

line3=f.readline()
print(line3,type(line3))

line4=f.readline()
print(line4,type(line4))

line5=f.readline()
print(line5=="")
f.close()
'''

line=f.readline()
while(line != ""):
    print(line)
    line=f.readline()
f.close()  

# a -appending

string="coding is my passion"
f=open("sample.txt","a")
f.write(string)
f.close()


# with statement
f=open("file.txt")
print(f.read())
f.close()

#the same can written using with statement like this:
with open("file.txt") as f:
     print(f.read())
#you dont have to excpicitily close the file     