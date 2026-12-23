# ------------------------------------------------practice sheet 1------------------------------------------------------------------------------
##DATE:13/09/26
##Q1.Write a Python program to print the first character of the given string.  
"""word = input("Enter a word: ")
if len(word) > 0 and word.isalpha():
        print(f"The first character of the given string is: {word[0]}")
else:
        print("Please enter a valid alphabetic string.")
"""
##Q2.Write a Python program to print the last three characters of the given string.
"""a=input("enter a string :")
if len(a)>0 and a.isalpha():
    print(f"the last three letters is:-{a[-3::1]}")
else:
    print("use a valid string!") """ 

##Q3.Write a python program to reverse the given string using slicing"
"""a=input("enter a string :")
if len(a)>0 and a.isalpha():
    print(f"The Reverse order of the string is:-{a[::-1]}")
else:
    print("use a valid string!")"""

##Q4.write a python program to print every second character of the string
"""a=input("enter a string :")
if len(a)>0 and a.isalpha():
    print(f"the every second of the string is:-{a[::2]}")
else:
    print("use a valid string!")"""

##Q5.the numbers are given as strings.convert them into integers and print their sum
"""a="25"
b="15"
print(f"The sum of a and b is: {int(a)+int(b)}")"""

##Q6.The numbers are given as strings.convert them into strings and find their remainder
"""a="27"
b="5"
print(f"The remainder of a and b is:{int(a)%int(b)}")"""

##Q7.Take a number as an input and print the cube of it 
"""a=float(input("enter the number:"))
print(f"the cube of the given number is: {a**3}")"""

##Q8.Take three numbers as input and print their total and average
"""a=float(input("enter three numbers:"))
b=float(input())
c=float(input())
sum= a+b+c
average=sum/3
print(f"The sum of all three values is {sum} and their average is{average}")"""

##Q9.take the price and discount percentage as input .calculate the discount amount and final price.
"""a=float(input("enter the amount:"))
b=float(input("enter the discount percentage:-"))
discount_Amount=b/100*a
final_price=a-discount_Amount
print(f"The discount amoouont is{discount_Amount} and final price is {final_price}")"""

##Q10.Take the tempreature in celcius as input and convert it into fahrenheit.
"""a=float(input("Tell the Temperature(in Celsius):-"))
print(f"The current Temperature in Farenheit is:-{(a*(9/5))+32} ")"""
# ------------------------------------------------practice sheet 2------------------------------------------------------------------------------
##DATE:14/09/26
##Q1.Take three inputs and tell which one is greater 
"""a=float(input("Tell first value:-"))
b=float(input("Tell second value:-"))
c=float(input("Tell third value:-"))
if a==b==c:
    print("all three are equal")
elif a==b: 
    if a>c:
        print(f"Two of them are equal and {a} is greater ")
    else:
        print(f"Two of them are equal and {c} is greater ")
elif c==a:
    if a>b:
        print(f"Two of them are equal and {a} is greater")
    else:
        print(f"Two of them are equal and {c} is greater")
elif a>b and a>c:
    print(f"{a} is greater than {b} & {c} ")
elif b>a and b>c:
    print(f"{b} is greater than {a} & {c}")    
else:
    print(f"{c} is greater than {a} & {b}")"""

##Q2.
# ------------------------------------------------practice sheet 3------------------------------------------------------------------------------
##DATE:15/09/26
##Q1.POSITIVE OR NEGATIVE
#write a python program to check whether the number is positive or negative.
"""a=int(input("tell the number:-"))
if a>=0:
    print(f"{a} is positive ")
else:
    print(f"{a} is negative")"""

##Q2.EVEN OR ODD
#write a program to check whether a number is even or odd
"""a=int(input("enter the number:-"))
if a%2==0:
    print(f"{a} is even")
else:
    print(f"{a} is odd")"""

##Q3.VOTING ELIGIBILITY
#Write a program to check whether a person is eligible to vote.Age should be 18 or above
"""a=float(input("Enter your age:-"))
if a<100:
  if a>=18:
    print("you are eligible for vote")
  else:
    print("You are not eligible for vote")
else:
  print("enter a valid age")"""

##Q4.GREATER NUMBER 
#Write a program to to check which of two number is greater 
"""a=int(input("enter your number:-"))
b=int(input("enter your another number:-"))
if a>b:
    print(f"{a} is greater")
else:
    print(f"{b} is greater")"""

##Q5.PASS OR FAIL
#write a program to check whether a student has passed or failed.passing marks are 40 
"""a=float(input("enter your marks:"))
if a<=100:
  if a>=40:
    print("you are passed")
  else:
    print(" sorry!you failed")
else:
  print("enter a valid marks")"""

##Q6.CHECK ZERO
#write a program to check whether a number is zero or not
"""n=int(input("tell your number:"))
if n==0:
    print("number is zero")
else:
    print(f"{n} is not zero")"""
    

##Q7.DIVISIBLE BY 5
#write a program to check whether a number is divisible by 5 
"""a=float(input("Enter your number:-"))
if a%5==0:
    print("it is divisible by 5")
else:
    print("it is not divisible by 5")"""

##Q8.MAXIMUM OF TWO NUMBERS
#write a program to print the maximum of two numbers.
"""n=int(input("tell your number:"))
f=int(input("tell your 2nd number:"))
if n>f:
    print(f"{n} is greater")
elif n==f:
    print("Both are equal")
    
else:
    print(f"{f} is greater")"""

##Q9.TEMPERATURE CHECK
#write a program to check whether the temperature is hot or not.Consider temperature above 30 degree as hot 
"""T=float(input("Enter Temperature:"))
if T>30.00:
        print("It's Hot ")
else:
    print("not that much  hot ")"""

##Q10.PASSWORD CHECK
#write a program that checks whether the entered password is correct.Assume that correct password is"python123"
"""p=input("enter the password:")
if p =="python123":
      print("correct password")
else:
      print("wrong password")
"""
# ------------------------------------------------practice sheet 4------------------------------------------------------------------------------
##DATE->16/09/2026
##Q1.
"""n=int(input("Enter attendence:->"))
if n<75:
    print("you are not eligible for exam")
else:
    print("you are eligible for exam")"""

##Q2.
"""n=int(input('enter your amount:->'))
if n<5000:
    print("20% Discount")
else:
    print("10% Discount")"""

##Q3.
"""n=int(input("enter your age:->"))
if n<=5:
    print("baby")
elif n<=13:
    print("child")
elif n<=18:
    print("Teenager")
else:
    print("Adult")"""
    
##Q4.
"""t=int(input("enter temperature:->"))
if t<=15:
    print("cold")
elif t<=30:
    print("normal")
else:
    print("hot")"""

##Q5.
"""s=int(input("enter your speed:->"))
if s<=30:
    print("very slow")
elif s<=60:
    print("slow")
else:
    print("high speed")
"""

##Q6.
"""n=int(input("enter your salary"))
if n<=20000:
    print("low salary")
elif n<=40000:
    print(" average salary")
elif n<=70000:
    print("good salary")
else:
    print("high salary")
"""

# ------------------------------------------------practice sheet 5------------------------------------------------------------------------------
##DATE->17/09/2026
##Q1. E- commerce return system
"""d=8
a=int(input("Enter product category:-\n 1. Electronics\n 2.clothing\n 3.food\n:-> ")) #
b=int(input("enter your date of purchase:-\n:->"))
c=int(input("is product opened?\n1. opened \n2.closed\n:->"))
if a in range(1,4):
    if b in range(8,32):
        if c in range(1,3):
            if a==1:
                if b< d+7:
                    if c==2:
                        print("Return accepted")
                    else:
                        print("return depend on condition")
                else:
                    print("return period expired")
            elif a==2:
                if b<d+15:
                    if c==2:
                        print("Return accepted")
                    else:
                        print("return depend with condition")
                else:
                    print("return period expired")
            elif a==3:
                print("food items can\'t be returned or replaced")
            else:
                print("select any option between 1 and 3 ")"""

##Q2.
"""a=int(input("enter your age:->"))
b=int(input("do you have a learner license:->"))                
c=int(input("did you passed the  driving test:->"))
if a in range(0,101):
    if b in range(1,3):
        if c in range(1,3):
            if a>=18:
                if b==1:
                    if c==1:
                        print("license appproved")
                    else:
                        print("retake driving test")
                else:
                    print("get learner license first")
            else:
                print("you are not eligible")
        else:
            print("choose from the given option")
    else:
        print("choose from the given option")
else:
    print("choose from the given option")"""

##Q3.
"""a=int(input("select plan type:-\n 1.basic\n 2.premium\n:->"))
b=int(input("data usage(in GB):-"))
c=int(input("auto renewal:->\n 1. yes \n 2. no \n :->"))
if a in range(1,3):
    if c in range(1,3):
        if a==1:
            if b <=100:
                print("price is 499₹")
            elif b>300:
                if c==1:
                    print("price is 599₹")
                else:
                    print("upgrade to premium")
        if a==2:
            if b <=300:
                if c==1:
                    print("price is 799₹")
                else:
                    print("price is 849₹")
            elif b>300:
                print("premium limit exceeded")
        else:
            print("select a  valid option")
    else:
        print("select a  valid option")
else:
    print("select a  valid option")
"""

##Q4.restaurant table booking:->
a=int(input("number of guest:->"))
b=int(input("table type:\n 1.normal \n 2.private\n :->"))
c=int(input("special occasion:_\n 1.yes\n 2. no\n :->"))
if a in range (1,21):
    if b in range(1,3):
        if c in range(1,3):
            if b==1:
                if a<=6:
                    print("booking available")
                else:
                    print("booking not available")
            if b==2:
                if a<=10:
                    if c==1:
                        print("private table with decoration booked")
                    else:
                        print("private table booked")
                else:
                    print("maximun 10 guest allowed")

##Q5.
"""a=int(input("enter percentage:-"))
b=int(input("enter family income(in lakhs):-"))
c=int(input(" is there anny sports achivement:->\n 1.yes\n2.no\n:->"))
if a in range(1,101):
    if b>1:
        if c in range(1,3):
            if a>=80:
                if b<=3:
                    print("full scholarship")
                else:
                    if c==1:
                        print("partial scholarship")
                    else:
                        print("no scholarship")
            elif a in range(60,80):
                if c==1:
                    print("sports scholarship")
                else:
                    print("no scholarship")
            else:
                print("not eligible for scholarship")
        else:
            print("enter valid value")
    else:
        print("enter valid value")
else:
    print("enter valid value")"""

# ------------------------------------------------practice sheet 6------------------------------------------------------------------------------
#date-> 18/09/2026
##Q1.
"""a=int(input("enter your number:-"))
for i in range(1,a+1):
    print(i)"""

##Q2.
"""n=int(input("enter number:-"))
for i in range(1,n+1):
    if i%2==0:
        print(i)
    continue """

##Q3.
"""n=int(input("enter number:"))
for i in range(1,n+1):
    if i%2!=0:
        print(i)
    continue"""

##Q4.
"""n=int(input("enter number:-"))
s=0#sum
for i in range(1,n+1):
    s+=i
print(s)"""

##Q5.
"""n=int(input('enter number:->'))
print("your table is")
for i in range(1,11):
    print(f"{n}*{i}={n*i}")"""
    
##Q6.
"""n=input("enter word:->")
for i in n:
    print(i)"""

##Q7.
"""n=int(input('enter number:->'))
print("your table is")
for i in range(1,11):
    print(f"{n}*{i}={n*i}")"""

# ------------------------------------------------practice sheet 7-----------------------------------------------------------------------------
#Date-19/06/26
##Q1.
"""n=int(input("enter your age:->"))
if n in range(1,101):
    if n<18:
        print("you are not eligible for NEET")
    else:
        print("you are eligible for NEET")"""
        
##Q2.
"""a=1000000
n=float(input("enter amount to withdraw:-"))
if n<a:
    print("Insufficient balance")
else:
    print("you can withdraw your amount")"""
    
##Q3.
"""n=float(input("enter temperature"))
if n in range(-273.15,373.15):
    if n<30:
        print("cold temp")
    else:
        print("hot temp")"""

##Q4.
"""n=int(input("enter marks:->"))
if n in range():
    if n<50:
        print("failed")
    else:
        print("passed")"""

##Q5.
"""n=int(input("enter pin:->"))
if n in range(00000,99999):
    if n==12345:
        print("correct password")
    else:
        print("wrong password")
else:
    print("enter 5 digit pin!!!")
"""

##Q6.
"""n=float(input("enter amount:->"))
if n>=2000:
    print("you are eligible for discount")
else:
    print("you are not eligible for discount")"""

##Q7.
"""n=int(input("enter number:->"))
if n<0:
    print("negative")
else:
    print("positive")"""

##Q8.
"""n=int(input("enter your attendence:->"))
if n in range(1,101):
    if n>=75:
        print("you are eligible for for end sem")
    else:
        print("you are not eligible")
else:
    print("enter valid attendence")"""

##Q9.
"""tries=0
invalidtry=0
cheat=0
while True:
    try:
        n=int(input("enter your pin:->"))
        if n in range(0000,9999):
            if n==9999:
                print("Access granted")
                break
            else:
                print("incorrect pin\n try again")
                tries+=1
        else:
            print("pin is in between 0000 and 9999")
            invalidtry+=1
        if tries==3:
            print("you have tried more than 3 times\n acces denied")
            break
        if invalidtry==3:
            print("you are just playing with system\n account blocked")
            break
    except ValueError:
        print("enter integer as your pin")   
        cheat+=1
    if cheat==3:
        print("you are trying to cheat with system")"""


##Q10.
"""n=int(input("enter amount:->"))
if n<=1000:
    print("delivery charges applied")
else:
    print("free delivery")"""

# ------------------------------------------------practice sheet 8-----------------------------------------------------------------------------

##DATE:->21/09/2026
##Q1.PRINT SQUARES
"""n=int(input("enter the range of numbers:->"))
for i in range(1,n+1):
    print(i**2,end=" ")"""

##Q2.MULTIPLE OF 5
"""n=int(input("enter the range of numbers:->"))
for i in range(1,n+1):
    if i%5==0:
        print(i,end=" ")"""
        
##Q3.COUNT EVEN NUMBERS
"""n=int(input("enter number to count:->"))
for i in range(n+1):
    if i%2==0:
        print(i,end=" ")"""
        
#Q4.SUM OF EVEN NUMBERS
"""n=int(input("enter your number"))
a=0
for i in range(n+1):
    if i%2==0:
        a+=1
        continue
print(a)"""

#Q5.REVERSE COUNTING WITH EVEN NUMBERS
"""n=int(input("enter number:-"))
for i in range(n,-1,-1):
    if i%2==0:
        print(i)
        continue"""
        
#Q6.
"""p= 0
neg=1
n=int(input("enter how many integer you need check:->"))
print("enter your numbers:->")
for i in range(1,n+1):
    a=int(input(f"{i}."))
    if a>=0:
        p+=1
    else:
        neg+=1
print(f"your positive numbers are :->{p}")
print(f"your negative numbers are :->{neg}")"""

#Q7.
"""
a,c=0,0
n=input("enter your word:->")
for i in n:
    if i in "aeiouAEIOU":
        a+=1
    else:
        c+=1
print(f"the total vowel is {a}\n and the total consonant is {c}")"""

#Q8.
"""c=0
a=input('enter your word:->')
b=input("enter the letter you want to check:->")
if len(b)==1:
    for i in a:
        if i==b:
            c+=1
print(f"your letter repeats {c} times")"""

# ------------------------------------------------practice sheet 9-----------------------------------------------------------------------------
##DATE->22/09/26
#Q1.
"""p,a=0,0
print("enter your attendence:->")
for i in range(1,8):
    n=input(f"day {i}.:-> ")
    if n.isalpha():
        if n in "pP":
            p+=1
        elif n in "aA":
            a+=1
        else:   
            print("enter valid attendence")
            while True:
                n=input(f"day {i}.:-> ")
                if n in "pP" :
                        p+=1
                        break
                elif n in "aA":
                        a+=1
                        break
    else:
        print(f"enter valid entry\n "" this  type of entry is not allowed")
print(f"you were present for {p} days and absent for {a} days")"""




#Q2.
"""p,a=0,0
n=int(input('total number of product you want to inspect:->'))
print("inspection of product")
for i in range(1,n+1):
    ins=input(f"{i}.:->")
    if ins=="good":
        p+=1
    elif ins=="bad":
        a+=1
    else:
        print("enter valid entry")
print(f"your have {p} good products and {a} bad products")"""

#Q3.
"""g=str()
s=str()
sum=int()
print("enter your everyday saving(in ₹):->")
for i in range(1,8):
    n=int(input(f"day {i}:->"))
    sum+=n
    if n>500:
        g+=f" {i},"
    else:
        s+=f" {i},"
print(f"your total saving of the week is{sum}\n saving greater than 500 is on{g}th day \n ans smaller than 500 is on{s}th day")"""

#Q4.
"""g=str()
s=str()
sum=int()
print("enter your everyday electricity consumption(in kwh):->")
for i in range(1,8):
    n=int(input(f"day {i}:->"))
    sum+=n
    if n>10:
        g+=f" {i},"
    else:
        s+=f" {i},"
print(f"your total consumption of the week is{sum}\n consumption greater than 10 is on{g}th day \n and smaller than 500 is on{s}th day")
"""

#Q4.
"""p,a=int(),int()
days=["monday","tuesday","wednesday","thursday","friday","monday","tuesday","wednesday","thursday","friday"]
for i in range(1,11) and range(len(days)):
    n=input(f"{i+1}.Day:{days[i]}:->").lower()
    if n.isalpha():
        if n=="p":
            p+=1
        elif n=="a":
            a+=1
        else:
            print("enter valid attendence")
            while True:
                n=input(f"{i}.Day{days[i]}:->").lower()
                if n in "p" :
                        p+=1
                        break
                elif n in "a":
                        a+=1
                        break
    else:
        print(f"enter valid entry\n "" this  type of entry is not allowed")

ap=(p/(p+a))*100
if ap>=75:
    print(f"your total attendence is {ap}\n congratulation for having 75%+ attendence")
else:
    print(f"your total attendence is {ap}\n sorry you dont have 75%+ attendence")"""

# ------------------------------------------------practice sheet 10-----------------------------------------------------------------------------

##DATE:->23/09/2026
#Q1.
"""div=0
n=int(input('enter your number:->'))
for j in range(1,n+1):
    for i in str(j):
        sum=0
        sum+=int(i)
        if sum%3==0:
            div+=1
print(div)"""

#Q2.
"""large=0
n=int(input("enter how many value you want to compare:->"))
for i in range(1,n+1):
    e=int(input(f"{i}.:->"))
    if large<e:
        large=e
print(f"your largest value is: {large}")"""

#Q3.
"""sum=0
n=int(input("enter how many value you'll enter :->"))
for i in range(1,n+1):
    e=int(input(f"{i} :->"))
    sum+=e
print(f"your average is{sum/n} ")"""

#Q4.
"""sum=0
n=int(input('enter your number:->'))
temp=n
for i in range(1,n//2+1):
    if n%i==0:
        sum+=i
if sum==temp:
    print(f" {n} is a perfect number")
else:
    print(f"{n} is not a perfect number")"""

#Q5.
"""n=int(input('enter your number:->'))
for i in range(1,n+1):
    if i%10==0:
        print(i)"""

# ------------------------------------------------practice sheet 11-----------------------------------------------------------------------------

##DATE:->24/09/26
##que 1.
"""even,odd=0,0
n=int(input("enter your range of numbers:->"))
for i in range(n+1):
    if i%2==0:
        even+=i
    else:
        odd+=i
if even>odd:
    print(f"the diff between the sum of even and odd is{even-odd}")
else:
    print(f"the diff between the sum of even and odd is{odd- even}")"""

##que 2.
"""large=0
n=int(input("enter the numbers you want to compare:-> "))
print("enter your number:->")
for i in range(1,n+1):
    e=int(input(f"value {i}.=")) 
    if e>large:
        large=e
print(large)"""

##que 3
"""n=int(input("enter your numbers:->"))
pno=None
for i in range(n):
    e=int(input(f"{i+1}."))
    if pno!=None:
        if pno>e:
            pno=e     
    elif pno==None:
        pno=e
print(f"smallest number is:-> {pno}")"""

##Que 4.
#m1.only if zero is in last
"""count=0
n=int(input("enter your number:->"))
for i in range(n):
    e=int(input(f"{i+1}."))
    if e%10==0:
        count+=1
print(f"total numbers which contain the digit zero in last  are :{count}")
"""

#m2-
"""a=0
n=int(input("enter your number:->"))
for i in range(n+1):
    i=str(i)
    if i[-1]=="5":
        a+=1
print(f"total no ending with 5 are:{a}")"""
#m3- if zero is in somewhere in the number
#try 1
"""n=int(input("enter your number:->"))
totalZero=0
for i in range(n):
    e=int(input(f"enter the number:->{i+1}."))
    zeroCount=str(e).count("0")
    totalZero+=zeroCount
    print(f"the number of zero in this number {i+1}.{e}is:{zeroCount}")
print(f"the total zero in all enteries is:{totalZero}")
"""
#try 2 ## by function

##que 5.:->
a=0
n=int(input("enter your number:->"))
for i in range(n+1):
    i=str(i)
    if i[-1]=="5":
        a+=1
print(f"total no ending with 5 are:{a}")



##Que 6.->
##method 1 . without using for loop vs
"""
n=int(input("enter your number:->"))
l=len(str(n))
n=str(n)
if n[0]==n[l-1]:
    print("both are same ")
else:
    print("both are not same")
"""

#method 2.- 
#by using the "map()" and the "*_" 

"""n=(input(f"enter your number:->"))
f,*_,l=map(int,n)                      
if f==l:
    print("same")
else:
    print("not same")"""

# ------------------------------------------------practice sheet 12----------------------------------------------------------------------------

##DATE:->28/09/2026
##que1 
"""new=0
n=int(input("enter your number:->"))
while n!=0:
    a=n%10
    n=n//10
    new=new*10+a
print(new)"""

##que2
"""new=0
n=int(input("enter your number:->"))
check=n
while n!=0:
    a=n%10
    n=n//10
    new=new*10+a
if new==check:
    print("palindrome")
else:
    print("not a palindrome")
"""

##que 3.
"""count=0
n=int(input("enter your number to check:->"))
while n!=0:
    a=n%10
    n=n//10
    if a>=5:
        count+=1
print(f"total number which are greater than 5 are {count}")"""

##que 4
"""p=1
n=int(input("enter your value:->"))
while n!=0:
    a=n%10
    n=n//10
    p=p*a
print(f"the product of the digits is {p} ")
"""

##que 5.
"""n=int(input("enter your number:->"))
while n!=0:
    a=n%10
    n=n//10
    if a==7:
        print("present")
        break
else:
    print("not present")"""

##que 6.
""" count=0
n=int(input("enter your number:->"))
while n!=0:
    a=n%10
    n=n//10
    if a%3==0:
        count+=1
print(count) """

##que 7
""" n=(input("enter your number:->"))
len= len(n)
nn=0
for i in range(len):
    nn=nn*10+9
print(nn) """

##que8
""" n=int(input("enter your value:->"))
l=float("-inf")
l2=float("-inf")
while n!=0:
    a=n%10
    n=n//10
    if a>l:
        l2=l
        l=a
    elif a> l2:
        l2=a
print(l2) """

##que 9
""" n=int(input("enter your digit:->"))
while n!=0:
    a=n%10
    n=n//10
    if a%2!=0:
        print("not every digit is even!!!")
        break
else:
    print("every digit is  even") """

##que 10
""" n=int(input("enter your number:->"))
n=n//10
print(n) """

# ------------------------------------------------practice sheet 13----------------------------------------------------------------------------

##DATE:-> 29/09/2026
##que 1
""" def factorial(a):
    if a==1 or a==0:
        return 1
    return a*factorial(a-1)
sum=0
n=int(input("enter your number:->"))
temp=n
while n!=0:
    a=n%10
    sum+=factorial(a)
    n=n//10

if sum==temp:
    print("strong number")
else:
    print("not a strong number") """

##que2:->
""" sum=0
n=int(input("enter your number:->"))
num=str(n)
l=len(str(num))
temp=n
while n!=0:
    a=n%10
    sum+=(a**l)
    n=n//10
if temp==sum:
    print("it is an armstrong number")
else:
    print("not an armstrong number") """

##que3
""" n=int(input("enter your number:->"))
d=int(input("enter the digit:->"))
freq=0
while n!=0:
    a=n%10
    if a==d:
        count+=1
if freq==0:
    print("the digit doesn't exist in number")
else:
    print(f"the number {d} appers {count} times") """

##que4 
""" i=1
n=int(input("enter your number:->"))
while True:
    if n/i==i:
        print(f"perfect square of {i}")
        break
    i+=1
else:
    print("not a perfect square") """

##que 5 
""" n=int(input("enter the  number:->"))
a=0
b=0
while n!=0:
    num=n%10
    if num>a:
        b=a
        a=num
    elif num>b and num <a:
        b=num
    n=n//10
print(f"largest number is {a} and 2nd largest is {b}") """

# ------------------------------------------------practice sheet 14----------------------------------------------------------------------------

##DATE:-> 1/10/2026
##QUE1
""" n=int(input("enter your number:->"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
        j+=1
    print() """

##que 2
""" n = int(input("enter your number :->"))
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j, end="")
    print()
 """

#que3 
""" n=int(input("enter your number:->"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end="")
    print() """

# ------------------------------------------------practice sheet 15----------------------------------------------------------------------------

##DATE:->05/10/2026
#Que 1
""" def add(a: int, b: int) -> int:
    return a + b
print(add(22, 1)) """

#que 2:->
""" def EvenOddchecker(x:int) -> int:
    if x%2==0:
        return "x is even"
    else:
        return "x is odd"
print(EvenOddchecker(2345)) """

#que 3:->
""" def square(a:int) -> int:
    return a**2
print(square(5)) """

#que 4:->
""" def Maximum(x:int,y:int)->int:
    return max(x,y)
print(Maximum(22,234)) """

#que 5:->
""" def check_number(x:int) ->int:
    if x>0:
        return "x is positive"
    else:
        return "x is negative"
print(check_number(int(input("enter your number:->")))) """

#que 6:->
""" def simple_interst(p:float,r:float,t:int)-> float:
    return (p*r*t)/100
print(simple_interst(float(input("enter your principal amount:->")),float(input("enter your rate of interst:->")),int(input("enter your time(in years):->"))))
 """
#que 7:->
""" def cube(x:int)-> int:
    return x**3
print(cube(int(input("enter your number:->")))) """

#que 8:->
""" def Eligible(age:int)->str:
    if age>=18:
        return "you are eligible"
    else:
        return "You are not eligible"
print(Eligible(int(input("enter your age:->")))) """

#que 9:->
""" def Factorial(x:int)-> int:
    if x==1:
        return 1
    else:
        return x*Factorial(x-1)
print(Factorial(int(input("enter your number:->")))) """

#que 10:->
""" def Count_digits(n:int)-> int:
    n = abs(n)
    if n < 10:
        return 1
    return 1 + Count_digits(n // 10)
print(Count_digits(int(input("enter your number:->")))) """

# ----------------------------------------------------practice sheet 16---------------------------------------------------------
#Date:->06/10/2026
#que 1 :->
""" def function_largest(x:int,y:int,z:int)->int:
    return max(x,y,z)
print(function_largest(int(input("enter your number:->\n 1st:->")),int(input("2nd:->")),int(input("3rd:->")))) """

#que 2:->
""" def is_prime(n: int, divisor: int = 2) -> bool:
    "Return whether n is prime, using recursion instead of a loop."
    if n < 2:
        return False
    if divisor * divisor > n:
        return True
    if n % divisor == 0:
        return False
    return is_prime(n, divisor + 1)
print(is_prime(22)) """

#que 3:->
""" def sum_of_digits(n:int)->int:
    n=abs(n)
    if n<10:
        return n
    return n%10 +sum_of_digits(n//10)
print(sum_of_digits(int(input("enter your digits:->")))) """

#que 4:->
""" def reverse_number(n:int)->int:
    n=str(n)
    n=n[::-1]
    return int(n)
print(reverse_number(1234))
 """

#que 5:->

def reverse_number(n: int) -> int:
    
    if n == 0:
        return 0
    return (n % 10) * (10 ** len(str(n // 10))) + reverse_number(n // 10)


def is_palindrome(n: int) -> bool:
    if n < 0:
        return False
    return  True if n== reverse_number(n) else False


print(is_palindrome(121))

#que 6:->

# ----------------------------------------------------practice sheet 16---------------------------------------------------------
# # --------------------------------------------------practice sheet 17---------------------------------------------------------
#date:-> 9/10/26
##que1
""" min=float("inf")
num=[12,5,23,8,17]
for i in range(len(num)):
    if num[i]<min:
        min=num[i]
print(min)

 """

##que2:->
n=[10,-5,20,-8,0,7]

