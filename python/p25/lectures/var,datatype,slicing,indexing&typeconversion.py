##class 1:variable & data types 
# DATE:-> 09/09/2026
##comments
"""for single line use Hashtags-#
# for multi line using docstrings- (""" """)
#For multi line comments you can also use triple single quotes(''' ''') """

##variable
"""variable are used for storing things"""
##rules of writing the variables
"""#1. you cannot start a variable with a number
#2.you cannot use space (in starting/between) the name of variables but can use space in the end of the variable name 
#3. you cant use special character except underscore(_)"""

## ways of writing variables 
"""#1. camel case
personOne="harsh"
# 2. pascal case     
PersonOne="harsh"
# 3. snake case
person_three="harsh" """
 
##data types 
"""things to store in variables have a specific datatypes """ 

##There are mainly 3 types of datatypes 
#1.integer 
"""any number that is positive or negative will be  considered integers"""
"""eg- a=23
print (type(a))"""

#float 
"""any number that is positive or negative will be considered floats """
v=12.5
print(type(v))
w=20/5
print(type(w))
print(w)

#complex
#the iota is denoted as j in python
a=12j
print(type(a))

#strings
#anything inside quotes is a strings (double or single quotes )
a= " akarsh vyas "
b='ghfjj'
print(a)

#boolean(true/false)
#always start with capital 
a =True 
b= False
print(a)

# -------------------------------------class 2: slicing and indexing-----------------------------------------------------------------------------------
 #10\9\2026
##string
"""every thing inside a string is unicode(just like ASCII valueof cpp) and to find you have to use ord() function 
chr() function- used to convert unicode value into character"""
#name= "A"
#print(ord("A"))
name= "Ashish" 
print(ord(name[0])) #use ord() function to find out the unicode value of first character of string. the output will be 65 and the value of A in string is 0 it is identified by index value 0 and the value of s is 1 and so on
 
##indexing
"""every element inside your string can be accessed using index
there are two types of indexing one is positive starting from 0 and one is negative, starting from -1"""
#s="robot 922"
#print(s[-5],s[4]) #output  t t 

 ##slicing
"""whenever you want to extract a portion of your string you can use slicing.
there are three points in slicing [start ,stop ,steps]
and three point take index value of  your string"""
"""a= "ROBOT 922"
print(a[0:5:1]) # output is ROBOT
print(a[6:9:1]) #output is 922"""

##Default value of slicing 
"""[0:last value:1]"""
# -----------------------------------class 3: Type conversion------------------------------------------------------------------
#11\9\2026
#type conversion 
#int() ,float(), str(),bool()
"""when you want to convert one data type to another data  type you have to use type conversion
int float and str are basic but if we talk about bool there are some falsy values 
(0,0.0,"",{},[],(),None,false)"""


##input and output
"""for providing the output you have only one thing and that is print()"""
#how you can use variable while printing 
"""name = "yash"
age = 20 
#first way 
print("hello how are you",name,"and your age is", age)

#second way 
print(f"hello how are you {name} and your age is {age}") # this is known as formatted string """


#input 
"""input are simple but make sure to have the right data types while taking the inputs """

name=input("tell your name:")
age = int(input("tell your age:"))
temp=float(input("tell the temperature:"))
print(name,age,temp)
# ---------------------------------------------------------------------------------------------------------------------------------
