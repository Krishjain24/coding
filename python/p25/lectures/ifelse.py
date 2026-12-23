###conditional statements and loops 
##1. if else
#Q1.voting eligiblity
# age= int(input("please tell your age:-")) 
# if age >=18 :
#     print("you are eligible for voting!")
# else:
#     print("you are not eligible for voting!")

##if elif ladder 
#Q2.wallet problem
# money=int(input("tell the note:-"))
# if money== 10:
#     print("I will have chocobar")
# elif money ==20:
#     print(" I will have soft drink") 
# elif money == 50:
#     print("I will have burger")    
# elif money == 100:
#     print("I will have silk")
# elif money == 200:
#     print("meal")
# elif money== 500:
#     print("2 meal")

#Q3. tell the greatest of two numbers
# a= float(input("tell two numbers"))
# b= float(input())

# if a>b:
#     print(f"{a}is greater")
# elif b>a:
#     print(f"{b}is greater")    
# else:
#     print("both are equal")

#Q4.even odd tester 
a= int(input("tell number:")) 

if a%2==0:
    print("even no:")
else:
    print("odd no:")

# ----------------------------------class 2---------------------------------------------------------------
###If else problem
##Q1.Take vowel as input and tell that whether the alphabet is vowel or consonant 
"""ch=input("tell the alphabet:")
if ch in "aeiouAEIOU":
    print("vowel")
else:
    print("consonant")"""

##Q2.Take input as marks and tell whether the student is pass or fail 
"""print("tell the marks of all 3 subjects:-")
maths=int(input("maths marks:"))
science=int( input("sci:-"))
english=int(input("eng:-"))
if maths>= 40 and science >= 40 and english >=40:
    print("pass")
else:    
    print ("fail")"""

#Q3.Take three number as input and tell that how many of them are equal
"""a=int(input("tell three numbers"))    
b=int(input())
c=int(input())
if a==b==c: #a==b and b==c
    print("all three are equal")
elif a==b or b==c or c==a:
    print("two numbers are equal")
else:
    print("all are different")"""    

#Q4.Movie ticket price according to age 
"""a=int(input("enter your age for price ticket"))
if a<5:
    print("ticket is free")
elif a<18:
    print("ticket is of 50")
elif a<60:
    print("Ticket is of 100")
else:
    print ("Ticket is of 120")"""

#Q5.number classification
# --------------------------------------------nested if else-------------------------------------------------------------------------------
##nested if question  Q1.check if the no is positive or greater than 10
# num=int(input("enter number"))
# if num>0:
#     print("positive")
#     if num>10:
#         print("greater than 10")
#     else:
#         print("less than 10")
# else:
#     print("non positive ")        

## 
# a=int(input("enter number:"))
# if a%2==0:
#     if a%4==0:
#      print("even and divisible by 4 ")
#     else:
#        print("even and  not divisible by 4 ")
# else:
#    print("odd number") 
# 
# atm withdrawal       

# pin=int(input("enter pin:"))
# if pin==1234:
#     print("your balance is 5000 rs")
#     amount=float(input("enter the amount to withdraw:"))
#     if amount<=5000:
#         print("withdraw successful")
#     else:
#         print("insufficient balance")
# else:
#     print("incorrect pin")

##
a=int(input("enter two numbers"))
b=int(input())
if a>=b:
    if a%2==0:
        print(f"{a} is greater and even")
    else: 
        print(f"{a} is greater and odd")
# elif a==b:
#     if a%2==0:
#         print("both are equal and even")  
#     else:
#         print("both are equal and odd")
else:
    if b%2==0:
        print(f"{b} is greater and even")
    else: 
        print(f"{b} is greater and odd") 

##        
# a=int(input("enter the number"))           
# if a==0:
#     print("zero")
# elif a>0:
#     if a     


