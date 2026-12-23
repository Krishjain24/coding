#sum of digits of a number 
"""# 123 1+2+3=6
n=int(input("enter number:")) #123
#while <condition >: for ex  while is used when we know ki kis condition
# tak loop run karana hai 
sum=0
while n!=0:
    # maths n/10 ex 123/10 =12.3
    # 123//10=12  (floor division - it removes the decimal part )
    # 123%10= 3
    sum+=n%10 #sum=sum+ n%10
    n=n//10  # to reduce the last value 
print(sum)"""
    
##use of try and except
"""try:
    n=int(input("enter number:"))
    for i in n:
        print(n%10)
except TypeError :
    print("this code doesnt work ")"""
    
## sum of digits of given number using for loop 
"""n=(input("enter your value:"))
s=0 #sum
for i in n:
    s+=int(i)
print(s)
"""
## if said that input is  in for m of integer 
"""n=int(input("enter your value:"))
s=0
for i in str(n):
    s+=int(i)
print(s)"""

##ATM pin verification system using while loop with errorhandling
"""print("welcome to krish jain ATM:-\n enter your pin\n remember you have only 3 tries and\n if you tried any cheating then your tries ends intantly ")
tries=3
try:
    while tries>0:
        n=(input("Pin:"))
        if len(n)==4 and n==1234: 
            print("Access granted\nwelcome to your account")
            break
        elif len(n)==4 and n!=1234:
            tries=tries-1
            if tries>0: 
                print(f"incorrect pin\nyou have only {tries} Tries left")
            elif tries==0:
                print("card blocked\n contact to your bank")
        else:
            print("pin is in between 0000 and 9999")
except ValueError:
    print("are you idiot!!! enter a valid entry")"""

# nums = [1,2,3,1,1,3]
# count=0
# for i in range(len(nums)):
#     for j in range(i,len(nums)):
#         if nums[i]==nums[j] and i<j:
#             count+=1
# print(count)
""" count=0
nums = [4,3,2,1]
for i in range(len(nums)):
    if i%10==nums[i]:
        count=i
        break
print(count)
 """

""" def Factorial(n):
    if (n==0 or n==1):
        return 1
    return n*Factorial(n-1)
print(Factorial(5)) """

""" a=[1,2,3,5,6,7,8,9]
def IsInsert():
    k=4 
    index=3
    a.append(None)
    ptr=len(a) -2
    while(ptr>=index):
        a[ptr+1]=a[ptr]
        ptr-=1
    a[index]=k
    print(a)

def IsDelete():
    index=3
    ptr=index
    

 """

# try:
#     import sklearn
#     from sklearn.linear_model import LinearRegression
#     import numpy as np

#     print(f"Success! scikit-learn version {sklearn.__version__} is installed.")

#     # Quick sanity check with a simple model
#     X = np.array([[1], [2], [3]])
#     y = np.array([2, 4, 6])
#     model = LinearRegression().fit(X, y)
#     print(f"Test prediction for 4: {model.predict([[4]])[0]}")

# except ImportError as e:
#     print("scikit-learn is NOT installed.")
#     print(f"Error details: {e}")

s="dfghjkhgf erghjhgf dfghjhg hgfd hgfd tgfd"
""" w= s.split("|")
print(w) """

nums = "6777133339"
""" a=""
for i in range(len(nums)):
    if nums[i]==nums[i-1]==nums[i-2] :
        if int(a)< int(nums[i]):
            a=nums[i]*3
print(a) """
split = "6777133339"
""" ans=""
answer=""
for i in range(len(split)-2):
    if (split[i]==split[i+1]) and( split[i+1]==split[i+2]):
        ans=split[i:i+3]
        if ans>answer:
            answer=ans
print(ans)

 """
""" 
nums1=[1,3,5] 
nums2= [2,4,6]
i=0
j=0
while (j<=(len(nums2)-1)) and (i<=(len(nums1)-1)):
    if (nums1[i]<nums2[j]) and (nums1[i+1]>nums2[j]):
        nums1.insert(i,nums2[j])
        j+=1
    else:
        i+=1
print(nums1) """

nums=[1,2,3,4,5,6,7,8,9]
print(nums[4::])


    