##loops
""" 1.range function 
range(start,stop steps)
"""
"""var =range(20,50,1) #range(20,50) because 1 is the default value 
# if we use 2 instead of 1 we get # range(20,50,2)

var= range(1,6,1)
for nums in var:
    print("hello sheryians ")

for i in  range(5):
    print(i)"""

"""for i in range(26,51):
   print(i)


for i in range(100,201):
   print(i)


for i in range(-32,42):
   print(i)


for i in range(10,-29,-1):
   print(i)"""

## 
"""a=int(input("enter no:-"))

for j in range(1,11):
        print(f"your table is {a} * {j} = {a*j} ")"""

# ----------------------------------------------------class 2---------------------------------------------------------------------

##print natural number upto n
"""n=int(input("enter the number:-"))
for i in range(1,n+1):
  print(i)"""

##print natural numbers ffrom n to 1 
"""n=int(input("enter the number:-"))
for i in range(n,0,-1):
    print(i)"""

##print table like 5*1=5
"""n=int(input("enter no:-"))
print("your table is")
for i in range(1,11):
        print(f" {n} * {i} = {n*i} ")"""

##print the sum of n natural numbers from 1 to n
"""n=int(input("enter the number:"))
b=0
for i in range(1,n+1):
    b=b+i
print(b)"""

##print the factorial of n
"""n=int(input("enter the number:-")) 
b=1 
for i in range(1,n+1):
    b*=i
print(b)"""

# ----------------------------------------------------class 3-------------------------------------------------------------------------
##find the factor of n
"""n=int(input("tell the numbers"))
a=1
print(1)
for i in range(a,n+1):
    a+=1
    if n%a==0:
        print(a)

for i in range(1,n+1): ##sir method 
    if n%i==0:          
        print(i)"""

## print the no of factors of n 
"""n=int(input("enter your no:"))
a=0 #count
for i in range(1,n+1):
    if n%i==0:
        a+=1
print(a)""" 

##check the number whether it is prime or not
"""n=int(input("enter your no:"))
a=0
for i in range(1,n+1):
    if n%i==0:
        a+=1
if a==2:
        print("prime")
else:
        print("composite")"""    
# ----------------------------------------------------class 4--------------------------------------------------------------------
##continue

for i in range(1,21):
    if i%2==0:
        continue
    print(i)

##prime number another approach by using break and else
"""n=int(input("enter no:"))
for i in range(2,n):
    if n%i==0:
        print("composite")
        break  
else:
    print("prime")"""

##check if a number is prime or not using break and else approach and also using half range 
"""n=int(input("enter no:"))
for i in range(2,n//2+1):  #“The greatest proper factor of a positive integer is at most half of the number.”
    if n%i==0:
        print("composite")
        break  
else:
    print("prime")"""

##print the prime numbres 
"""n=int(input("tell your range:")) 
for j in range(2,n+1):
    for i in range(2,(j//2)+1):
        if j%i==0:
            break
    else:
        print(j)"""

##hw-find the highest common factor 
# ---------------------------------------------------class 5----------------------------------------------------------------------
#find the highest common factor 
"""a=int(input("tell 2 numbers:"))
b=int(input())
if a>b:
    for i in range(b,0,-1):
        if b%i==0 and a%i==0:
            print(f"HCF is {i}")
            break
elif b>a:
    for i in range(a,0,-1):
        if b%i==0 and a%i==0:
            print(f"HCF is {i}")                  
            break
else:
    print(f"Both are equal and The HCF is {a}")"""  

##seperate the digits of 5379
a=int(input("tell the number"))
while a> 0:
    print(a%10)
    a=a//10
    
# ----------------------------------------------------class 6---------------------------------------------------------------------------
##sum of digits 
"""n=int(input("enter number:-"))
sum=0
while n!=0:
    sum+=n%10
    n=n//10
print(sum)
"""

##reverse the digit of given number 
"""a=int(input("enter number:-"))
b=0 #reverse 
while a!=0:
    b=b*10+a%10
    a=a//10
print(b)
    """

##palindrome number 
"""n=int(input("enter number:-"))
c=n  #we need to introduce this to save the value of n
a=0
while n!=0:
    a=a*10+(n%10)
    n=n//10 

if a==c:
    print("palindrome number")
else:
    print("non palindrome number")
"""
# -----------------------------------------------------class 7-------------------------------------------------------------------
## STRONG NUMBER
"""n=int(input("enter number:-"))
sum=0
temp=n
while n!=0:
    z=n%10
    fact =1
    for i in range(1,z+1):
        fact*=i
    sum=sum +fact
    n=n//10
if sum==temp:
    print("strong number")    
else:
    print("not a strong  number")"""
    
##NUMBER GUESSING GAME(1-100)
import random
num=random.randint(1,100)
tries=0
while True:
    tries+=1
    guess=int(input("guess your number between 1-100:"))
    if guess==num:
        print(f"congratulation you won in {tries} tries")
        break
    elif guess>num:
        print("Go a bit lower")
    else:
        print("Go a bit higher")


# -----------------------------------------------------------------------------------------------------------------------------------------------------

    
    
