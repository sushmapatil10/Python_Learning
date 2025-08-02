import random
# problem(1) read the file and check content prnset in file

'''file=open("poem.txt")
content=file.read()
if("twinkle" in content):
    print("the word twinkle is present in content ")
else:
    print("the word twinkle is not present in content ")    '''

# problem --2 game function


'''def game():
    print("you are plaing the game...")
    score=random.randint(1,62)
    #fetch the hiscore
    with open("hiscore.txt") as f:
        hiscore=f.read()
        if(hiscore!=""):
            hiscore=int(hiscore)
        else:
            hiscore=0    
    print(f"your score: {score}")
    if(score>hiscore):
        #write hiscore to the file
      with open("hiscore.txt","w") as f:
       f.write(str(score))
    return score   
game()

#problem 3---   multiplication table for 2 to 20 write another file

def generateTable(n):
   table=""
   for i in range(1,11):
     table+=f"{n}*{i}={n*i}\n"

   with open(f"tables/table_{n}.txt","w") as f:
     f.write(table)

for i in range(2,21):
   generateTable(i)'''

#  problem--4       docky worlds replce with ####
'''word="Donkey"
with open("file1.txt","r") as f:
   content=f.read()
contentNew=content.replace(word,"####")

with open("file1.txt","w") as f:
   f.write(contentNew)'''


#problem --5 list word replce with ####

words=["Donkey","bad","ganda"]
with open("file1.txt","r") as f:
   content=f.read()
for word in words:   
 content=content.replace(word,"#"*len(word))

with open("file1.txt","w") as f:
   f.write(content)

#problem 6--log file content python or not   
'''word="python"
with open("log.txt","r") as f:
  content=f.read()
  if(word in content):
    print("yes python is present")
  else:
    print("no, python is not preset")  '''

# problem 7 find the line number where python is preset
    
'''word="python"
 
with open("log.txt","r") as f:
  lines=f.readlines()
  
lineno=1
for line in lines: 
  if(word in line):
    print(f"yes python is present. line no:{lineno}")
    break
  lineno+=1
else:
    print("no, python is not preset")

#problem --8 write a programto make copy of text filethis file

with open("this.txt","r") as f:
  content=f.read()

with open("this_copy.txt","w")as f:
  f.write(content) '''        
#probelm --9 find out the file is identical & matches ths cotent of another file

'''with open("this.txt")as f:
  content2=f.read()

with open("this_copy.txt")as f:
  content3=f.read()

if(content2==content3):
  print("yes, this file are identical")
else:
  print("no, this file are no identical")    

# problem 10----program to wipe out the content of a file using python

with open("this_copy.txt","w")as f:
  f.write("")'''
#probelm-- 11program to write rename a file 

with open("old.txt") as f:
  content=f.read()
with open("renamed_by_python.txt", "w") as f:
  f.write(content)
