'''
1 for snake
-1 for water
0 for gun
'''
import random
computer= random.choice([-1,0,1])
youstr=input("Enetr your choice:")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"Snake",-1:"water",0:"Gun"}

you = youDict[youstr]

#by now we have 2 numbers (variable) you and computer
print(f"you choose: {reverseDict[you]}\ncomputer choose: {reverseDict[computer]}")

if(computer==you):
    print("its draw")
else:

   if(computer==-1 and you==1):
     print("You Win!")
   elif(computer==-1 and you==0):
     print("yoiu lose!") 
   elif(computer==1 and you==-1):
    print("you lose!")
   elif(computer==1 and you==0):
    print("you win!")
   elif(computer==0 and you==1):
    print("you lose!")
   elif(computer==0 and you==-1):
    print("you win!") 
   else:
    print("something went wrong!")                   


#shorthand logic
'''if((computer-you)==-1 or(computer-you)==2):
   print("you lose")
else:
  print("you win")'''   