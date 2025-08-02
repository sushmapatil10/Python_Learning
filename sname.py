name=(input("Enter name:"))
print(f"good morning {name}")

letter='''Dear <|name|>
 you are selected 
 <|Date|>'''
print(letter.replace("<|name|>","Sushma").replace("<|Date|>","10,april 2020"))

#find the the space in given string 
name1=(input("Enter string:"))
print(name1.find("is"))

#replace the string 
name2=(input("Enter name:"))
print(name2.replace("  "," "))

#add escape sequence character
letter1="Dear sir,\n  \ti am on leave today \nbecouse some health issue"
print(letter1)