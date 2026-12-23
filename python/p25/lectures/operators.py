##operator 1
##operators 
#arithmetic operator(+,-,*,/,//,%,**)
a=20 
b=30


"""print(a+b) #50 
print(a-b) #10
print(a*b) #600
print(20/5) #4.0 taken as float 
print(20//5) #4 it will remove the value after decimal 
print(5**2) # 25 exponential
print(62%5) # 2 remainder """

###Q1 take interst of principal ,rate and time and find out the simple interst # formula is (PRT/100)
""" method 1
a= int(input("principal:"))
b=float(input("rate:"))
c= int(input(" time:"))
si =(a*b*c)/100 
print (f"your simple intrerst is{si}")"""

""" method 2 
a= int(input("principal:"))
b=float(input("rate:"))
c= int(input(" time:"))
print(f"your simple intrerst is{(a*b*c*)/100}")
"""
### Q2 calculate compound interst 
"""a= int(input("principal:"))
b=float(input("rate:"))
c= int(input("time:"))
print (f"your compound interst is {(a*(1+(b/100))**c)-a} and your simple interst is{(a*b*c)/100}")"""


#assignment operator
a=10
a +=20
a-=30
a+=10
a//=2
a*=2
print(a)

# -------------------------------------------------class 2 ---------------------------------------------------------------------
##comparison operator
#(==,>,<,>=,<=,!=)
"""a=10
b=20"""
"""print(a==b) #left side and right side must be equal 
print(12.5>12) #it can compare between two datatypes 
print("ABC"< "ABD") # it compare ASCII value of strings word by word 

print(13.4>78) #false(float and int can be compared)
print(bool("")==False) #true (coz type conversion make them same datatype )
print("H">34) # error ( coz it convert string to ascii value) """

## logical operator 
""" when you have to get a single result out of multiple comparisons you have to use logical operator 
(and ,or not )
# 1.AND= AND operator says all the comparison must be  true
print(12!=12 and 12<13) # false
# 2.OR= OR says out of all the comparison any one can be true 
print(12!=12 or 12<13) #true
# 3. NOT= NOT operator converts true to false and false to true 
# print(not 12==12) # false """

#que
"""print((12==45 or 23== 45 or not 12!=12)and(bool(34) and 34==34))""" #true