## data structures ->used for storing multiple values eg- marksa of 70 marks
#they are of 4 types  list ,tuple ,set ,dictionary
#1.()-> tuples
#2.[]-> list
#3.{}-> set ,dictionary

##1.List
a=[]
print(type(a))   #<class 'list'>
#heterogeneous nature-> you can store multiple data types
"""a=["harsh",28,True,12.2,print()]"""
#INDEXING-> same as string
#mutable nature ->you can change the value of your list
"""l=[10,20,30,40,50]
print(l[1:4])"""  #[20, 30, 40]

"""l[0]=100000
print(l)""" #[100000, 20, 30, 40, 50]                                     

##loops on list:
"""l=[10,20,31,41,50]"""
#1. loop on values
"""for i in l:
    if i%2==0:
        print(i)"""

#2.loop on index:
"""for i in range(len(l)):
    print(i)
    print(f"{i}->{l[i]}")"""

# ---------------------------------------------------------list 1----------------------------------------------------------------
##list methods
l=[]
print(dir(list)) # to know all type of methods 

l.sort()
print(l)
    
"""help(list)"""  # to know all function with methods 

## list methods 
l=[10,20,30,40]
# 1. append 
"""l.append(50)
print(l)"""

#2.copy
"""b =l
l[0] =1000
print(b)"""

"""b =l.copy()
l[0] =1000
print(b)
print(l)"""

#3.count
"""a=[1,1,1,1,1,1,1,2,2,2,2,2,2,]
print(a.count(1))"""

##Q1.reverse the list without using reverse function 
#normal method(single pointer )

""" a=[10,20,30,40,50]
b=[]
for i in range (len(a)-1,-1,-1):
    b.append(a[i])
print(b) """


a=[10,20,30,40,50,60,70,80,90,100]
temp=len(a)-1
for i in range(0,len(a)//2-1):
    a[i],a[temp]=a[temp],a[i]
    temp=temp-1
print(a)

# ---------------------------------------list 2---------------------------------------------------------------------------------------
##practicesheet by dhruv bhaiya 
## reverse the given list by two pointer approach
#1. for even
"""l=[10,20,30,40,50,60]
temp=len(l)-1
for i in range(0,len(l)//2):
    l[i],l[temp]=l[temp],l[i]
    temp-=1
print(l)"""

"""arr=[10,20,30,40,50,60]
n=len(arr)
for i in range(0,n//2):
    arr[i],arr[n-i-1]=arr[n-i-1],arr[i]
print(arr)

"""

##Question 2
""" l=[10,-5,20,-3,0,8]
for i in range(0,len(l)):
    a=l[i]
    if a>0:
        print("positive",a,)
    elif a<0:
        print("negative",a,) """
        
""" list=[10,-5,20,-3,0,8]
print("positive:",end=" ")
for i in range(len(list)):
    element=list[i]
    if element>0:
        print(f"{element}",end=" ")
print("negative:",end="")
for element in list:
    if element <0:
        print(f"{element}") """
        
"""l=[10,20,0,8]
sum=0
for i in range(len(l)):
    a=l[i]
    sum+=a
print(f"average is {sum/len(l)}")"""
    
"""l=[10,20,0,8]
sum=0
for i in list:
    sum+=i
print(f"mean:->{sum/len(list)}")"""

""" l=[2,96,69,77,145,20] 
g=l[0] #assumed max value
index=0
for i in range(len(l)):
    a=l[i]
    if a>g:
        g=a
        index=i
print(f"your greatest one is {g} and index is{index}") """
# -----------------------------------------------------list 3----------------------------------------------------------------------
##que 1. find the missing number:->(condition- only one number is missing)
"""l=[1,2,3,5,6,7]
esum=0 #estimated sum
asum=0 #actual sum 
n=len(l)
for i in l:
    asum=((n+1)(n+2))/2
    esum+=i
print(f"the element missing is{asum-esum}")"""


arr=[1,2,4,5]
n=len(arr)
og_n=n+1 #original length after that missing number
#og_sum =((og_n)*(og_n+1))//2
og_sum=0 #original number
for i in range(1,og_n+1):
    og_sum+=i
real_sum=0
for elem in arr:
    real_sum+=elem
missing=og_sum-real_sum
print(missing)

##Q2.check list is sorted in assending order 
"""l=[10,20,30,40,50]
n=len(l)
for i in range(n):
    if l[i]<l[i+1]:
        print("sorted")
        break
else:
        print("not sorted")"""
        


##Q3.check list is sorted in desending  order
"""l=[10,20,30,40,50]
n=len(l)
for i in range(n):
    if l[i]>l[i+1]:
        print("sorted")
        break
else:
        print("not sorted")"""

##Q4. check if the list is sorted(able to fulfill both condition assending and decending)
"""l=[10,20,30,40,50,60]
n=len(l)
for i in range(n):
    if l[i]<l[i+1]:
        print("sorted in assending order")
        break
    elif l[i]>l[i+1]:
        print("sorted in desending order")
        break
"""

l=[1,2,3,3,2,1]
n=len(l)
for i in range(0,n//2):
    if l[i]!=l[n-i-1]:
        print()

# ------------------------------------------------------dictionary 1---------------------------------------------------------------------------------
""" dictionary 
1. annotated by {curly braces}
2.dictionary is a combination of multiple keys:values
3. dictionaries are mutable 
4.dictionaries are heterogeneous
5.dict are ordered
6. in dict key will always be UNIQUE but value can be duplicate
7.for creating and assigning new values<dict name>[key]=value"""
# d={} #empty string 
""" d={1:10,2:20,3:30}
print(d[1])
d[3]=100
print(d)

d[5]=50 # creating and assigning new values
print(d) """

#agar hum direct loop run karte hai dict pe to we will get keys 
""" d={1:10,2:20,3:30}
for i in d:
    print(i,d[i]) """

#methods in dictionaries
#1..keys():-> to print or give only KEYS from the dictionaries
# to print single key we need loop with if condition
"""d={"a":1.0,"b":2.0,"c":3.0}
print(d.keys())"""
""" d={"a":1.0,"b":2.0,"c":3.0}
for i in d:
    if i=="a":
        print(i) """


#2..values():-> will give all the values from the dictionaries
"""d={"a":1.0,"b":2.0,"c":3.0}
print(d.values())"""

#3. .items():-> to gety both keys and values from the dictionaries
""" d={"a":1.0,"b":2.0,"c":3.0}
print(d.items())
 """
## to print key and value in a single loop 
""" d={"a":1.0,"b":2.0,"c":3.0}
for key,value in d.items():
    print(key,value)
 """

#4. .pop(key):-> remove the  key and value from the dictionaries
""" d={"a":1.0,"b":2.0,"c":3.0}
d.pop("b")
print(d)
 """

# ----------------------------------------dictionary 2--------------------------------------------------------------------------
 #5. .get() ->The .get() method safely retrieves a dictionary value by returning None or a
 #  custom fallback instead of crashing on missing keys.
""" d = {1:10,2:20,3:30}
print(d.get(4,"Not found"))
print(d.items())
print(d.values()) """


#6. .update ()-> to merge two dictionaries.
a = {"Ravi" : 80, "Devraj": 23}
b = {"tanish": 100," Akarsh": 100}
a.update(b)
print(a)


#7. .len()-> length of dictionary ( total number of keys.)
""" d = {1:10,2:20, 3:30,4:40}
print(len(d))
 """

##1Q. print each keys

""" d = {"ravi":80,"Rohan":33,"chirag":22,"Devraj":100}

print(d.keys())
 """
# ---------------------------------------tuple 1-----------------------------------------------------------------------------------
##tuple
""" a tuple is an ordered,immuatable collection,once you create it you cant change ,add or remove items
1. annonated by (parenthesis) 
2.tuple are ordered-there are indexes 
3. heterogeneous -mixed type values are allowed 
4.duplicate elelment are allowed
5. immuatable 
6. slicing - same as string and list"""


t=()    ##empty tuple
"""print(type(t))      # to print the type of data structure
t=(1,2,3,4,"hello",32.7,True)"""

## reverse the tuple using slicing 
"""t=(1,2,3,4,"hello",32.7,True)
print(t[::-1])
"""

## methods 
#1. .count()-> count the occourence of any value
#2. .index()-> show the index location of the first occuring element 

"""t=(1,,2,1,2,1,2)
print(t.count(1))
print(t.index(2))"""

""" 
OPERATIOIN
+ -> two tuple are concateate
"""
t1= (1,2)
t2= (3,4)
print(t1 + t2)
print(t2+t1*5+t2)


""" t=(1,2,[1,2,3])
t[2].append(100)
print(t[2]) """
# -------------------------------------------------------------set----------------------------------------------------
""" SETS
1.sets
2.sets are annoted by {} or set()
3.Empty {}-> dict but {1,2,3,4,} -> set.
4. Empty {} -> dict but {1,2,3,4} ->set.
5. sets are hetrogenous
6. sets are Unordered.
7. as sets don't have indexing we cannot replace anyvalue.
8. No duplicate 
"""
"""s  ={1,2,3,4}
print(type(s))
s1 = {1,2,3,4,True,80.2,"sample"}
print(s1)"""

"""
l  =[1,1,2,3,4,4,5]
print(set(l)"""

## METHOD OF SET
#1. .add(element) -> to add any element from set.
"""s = {1,1,2,3}
s.add(4) 
print(s)"""

#2. .remove(element)-> to remove any value from set
"""s = {1,1,2,3} 
s.remove(3)
print(s)"""

#3. .discard (element)-> if element is not present inside of set so it will not raise any error. 
"""s = {1,1,2,3}
s.discard(1)
print(s)"""

## difference between  remove and discard:-
""" remove() is strict- means if we remove a value which is not in set,it gives  Typeerror
whereas discard() is safe -It changes nothing and exits quietly if the item is missing.
"""



## SET OPERATIONS...
"""
1.UNION -> merge both the sets.
2.INTERSECTION -> Common element
3.Difference -> ese elements jo ek set but dusre mai nahi.
4.SYMMETRIC DIFFERENCE -> common element ko remove karke sata hai """

s1 = {1,2,3,4,5,}
s2 = {4,5,6,7,8}
print(f"union:={s1.union(s2)}")
print(f" intersection:={s1.intersection(s2)}")
print(f"difference:={s1.difference(s2)}")
print(f"difference:={s2.difference(s1)}")
print(f"symmetric_difference:={s1.symmetric_difference(s2)}")
""" 
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
print(f"Union -> {s1 | s2}")              # | -> can be used as union 
print(f"UINTERSECTION -> { s1 & s2}")     # & -> can be used as intersection 
print(f"difference:={s1- s2}")            # - -> can be used as  difference
print(f"symmetric_difference:={s1 ^ s2}") # ^ -> can be used as symmectric difference """

##frozenset 
"""
A frozenset is an immutable (unchangeable) version of a Python set. Once created, elements cannot be added, removed, or modified. Just like regular sets, they are unordered and automatically eliminate duplicate values.

## Key Characteristics
1.Immutable:->Methods like `.add()`, `.remove()`, or `.discard()` do not exist and will raise an `AttributeError`.
2.Hashable:-> Because they cannot change, `frozenset` objects can be used as **dictionary keys** or as **elements inside other sets** (which normal sets cannot do).

## Syntax & Quick Example
```python
# Creation from an iterable (list, tuple, set)
numbers = frozenset([1, 2, 2, 3])
print(numbers)  # Output: frozenset({1, 2, 3})

# Attempting to modify raises an error
# numbers.add(4) -> AttributeError
```

## Allowed Operations
You can still perform standard mathematical operations that return a **new** set object:
* `set1.union(set2)`
* `set1.intersection(set2)`
* `set1.difference(set2)`"""
""" 
s = frozenset([1,2,3,4,5])                #
s.add(6)
s.remove(1)

print(s) """


# s={"y"}
# for i in s:
#     print(i)

""" s={1,2,3,4,5,6,7,8,9}
p={2,3,5}
q={2,3,5}
if p==q:
    print("jeet gaye")
     """
# -------------------------------------------------------------------------------------------------------------------------------------

