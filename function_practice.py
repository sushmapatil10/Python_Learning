#function is group of statement perform the specific task
# two typs of function
  # 1.built in function ---print(), range(),len()   already defined in python
  # 2.User defined function..... defined by use like func(),sum()

# program for define function for  get average number

'''def avg():             #function  defination
  a=int(input("Enter number1:"))
  b=int(input("Enter number2:"))
  c=int(input("Enter number3:"))

  average=(a+b+c)/3
  print(average)

#function call 
avg()
print("thank you")
avg()

#program 2   function with argument
def func(name, ending):
   print("good morning,", name)
   print(ending)
   return "ok"

func("piya","thank you")
a=func("siya","thanks")
print(a)'''

#program 3   function with  default argument
def func(name, ending="thank you"):
   print("good morning,", name)
   print(ending)
   

func("piya")
func("saksham")