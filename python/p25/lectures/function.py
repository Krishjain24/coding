## function 
#they are of 2 types  1. user defined 2.inbuilt

"""#parameters and arguments
#whenever we want to accept a value in a function you have to use parameters
def addition(a,b): #parameters
    print(a+b)
#and whenever you want to provide value to those parameters you have to use arguments 
addition(12,12) #positional arguments 
addition(10,20)
"""
##return
"""def hello():
    return "how are you"
hello()
print(hello())"""

## print all the strong number between 1 to 100000
"""def strongnumber(a):
    temp=a
    sum=0
    while a!=0:
        fact=1
        for i in range(1,a%10+1):
            fact=fact*i
        sum=sum+fact
        a=a//10
        if temp== sum:
            print(temp)
            
for i in range(1,1000001):
    strongnumber(i)"""

##types of parameters and arguments 
#default -> we have to provide a default value to our parameters but it cannot be created before a normal parametes  
"""def addition(a,b,c,x=10,y=10):
    print(x+y)
    print(a+b)
    
addition(10,20,30)
addition()
   """
#positional vs default function
def xyz(a,b):
    print(a,b)

xyz(45,12) #positional arguments
xyz(b=12,a=45) 

# -------------------------------------function 2 -----------------------------------------------------------------------
def range(*args):
    print(args)
range(1,2,3)

def range(*args):
    if len(args)==1:
        a=(args)
range(1,2,3)
##recursion and backtracking 
#recursion
#print numbers from 1 to 30 without using for and while loop and multiple print function
def number(n):
    if n<=30:
        print(n)
        number(n+1)
number(1)
   
"""def number(n):
    print(n)
    if n==30:
        return
    number(n+1)
number(1)"""

# backtracking 
"""
def hello1():
    hello2()
    print("hello1")
def hello2():
    hello3()
    print("hello2")
def hello3():
    hello4()
    print("hello3")
def hello4():
    print("hello4")
hello1()
"""     
##
"""def number(n):
    if n==31:
        return 
    number(n+1)
    print(n)
number(1)  #output->30 to 1"""

##leetcode que 9 soln
# def isPalindrome( x) :
#         c=x
#         a=0
#         if x<0:
#             return False
#         if x>0:
#             while x!=0:
#                 a=a*10+x%10
#                 x=x//10
#             if a==c:
#                 return (True)
#             else:
#                 return False
# print(isPalindrome(121))      

        