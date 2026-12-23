# ----------------------------------------------online practice session 1--------------------------------------------------
##perfect number 
"""n=int(input("enter your numbers:"))
sum=0
for i in range(1,n//2+1):
    if n%i==0:
        sum+=i
if sum==n:
    print("perfect number")
else:
    print("non perfect number")"""
     
##Q2.Fibonacci series upto n terms 
"""n=int(input("enter number"))
a=0
b=1
c=a+b
for i in range(n):
    c=a+b
    a=b
    b=c
print(a,end=" ")"""

##minimum currency notes breakdown
""" n=int(input("enter total amount:"))
a=0
while n!=0:
    if n//500>500:
        a+=1 """

# ----------------------------------------------online practice session 2--------------------------------------------------

"""
# Q. ATM Machine Simulation
#
# Write a Python program to simulate an ATM machine with the following rules:
#
# 1. PIN Verification:
#    - Default correct PIN is 1234.
#    - User gets a maximum of 3 attempts to enter the correct PIN.
#    - If entered incorrectly 3 times, print "Card Blocked! Please contact your bank." and terminate.
#
# 2. Main Menu (runs continuously until user exits):
#    - Initial Account Balance = ₹5000. 
#    - If PIN is correct, show the menu options:
#        1. Check Balance
#        2. Deposit Cash
#        3. Withdraw Cash
#        4. Exit
#
# 3. Operations:
#    - Option 1: Display the current balance.
#    - Option 2: Ask for deposit amount, add it to balance, and display updated balance.
#    - Option 3: Ask for withdrawal amount.
#                If amount <= balance, deduct and print "Withdrawal Successful".
#                Otherwise, print "Insufficient Balance!".
#    - Option 4: Print "Thank you for using our ATM. Have a nice day!" and exit the loop.
#    - Any other option: Print "Invalid Choice! Please choose 1 - 4."
"""




"""
under attempts
pin input
pin check
under attempts -> menu 1,2,3,4
menu_select_option input
basis of the menu work krna hai 
exit -> 4 code stop
"""





""" correct_pin = 3605
balance = 500000
attempts = 10
pin_pass = False
pin_length = 0
#  this while is for checking user pin is correct or not 
# if correct we are doing this pin_pass a varaible as True otherwise False
while attempts > 0:
    input_pin = int(input("enter the pin : "))
    
    temp_pin = input_pin
    while temp_pin >0:
        pin_length+=1
        temp_pin= temp_pin//10
    
    # 1234 // 10 -> 123 -> 123//10 -> 12 -> 12//10 ->1 -> 1//10 ->0
    
    if pin_length == 4:
        
        if input_pin == correct_pin:
           # main menu open krna
          print("opening main menu")            
          pin_pass = True 
          break
        else:
                attempts-=1
                if attempts >0:
                    print(f"pin is incorrect password you have just {attempts}")
                else:
                    print("card blocked")
      
    elif pin_length>4:
        print(f"your pass greater than 4 is of {pin_length}password should be in 4 digits")
    elif pin_length <4:
        print(f"your pass is smaller than 4 of {pin_length}password should be in 4 digits")

            
atm_used =0
if pin_pass == True:
    while True:
        print("ATM MENU Welcome")
        print("1 Check Balance")
        print("2 Deposit Cash")
        print("3 Withdraw Cash")
        print("4 Exit")
        
        option = int(input("enter your choice (1-4)"))
        
        if option ==1:
            print(f"Your current balance is {balance}")
            atm_used+=1
        elif option ==2:
            atm_used+=1
            deposit_amount = int(input("enter the ammount to deposit"))
            if deposit_amount >0:
                balance += deposit_amount
                print(f"{deposit_amount} deposited done")
                print(f"Updated Balance {balance}")
            else:
                print("Invalid Deposit amount")
        elif option ==3:
            atm_used+=1
            withdraw_amount = int(input("enter the amount to withdraw"))
            if withdraw_amount > balance:
                print("Insufficient Balance")
            elif withdraw_amount <=0:
                print("Invalid Amount to withdraw")
            else:
                balance -= withdraw_amount
                print(f"congo sir collect your cash{withdraw_amount}")
                print(f"remaining balance is {balance}")
        elif option ==4:
            if atm_used == 0:
                print(" get lost you waste atm electricity")
            else:
                print("Thank you for using our ATM. Have a nice day!")
            break
        else:
            print(f"Invalid Option be in the options limits (1-4)")
                """
                
            
# first time 4  -> get lost you waste atm electricity



"""

# user password - > 4 digit 
# userpassword 4 se kaam ya jyda -> password should be 4 digit
user -> 3 digit -> your password is of 3 digit it should of 4
user -> 10 digit -> your password is of 10 digit it should of 4
# 4 -> 1000 se 9999

"""
# ----------------------------------------------online practice session 3-------------------------------------------------

##question1:->find the pair with the given sum
##find all pairs of elements whose sum quuals a given target
##Example:
##input :[2,4,3,5,7,8]
##target :10
##output:
##(2,8)
##(3,7)

"""n = [2,4,3,5,7,8,]
target = 10
arr = len(n)
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] + arr[j] == target:
            print(arr[i],arr[j])"""

##Question : check whether a List is a sublist of another List
##write a python prigtam to check whether all element of one list appear consecutively in another list,
##Example:
##input:
##arr= [10,20,30,40,50]
##sub = [20,30,40]
##output:
##sublist found
##itself
""" arr= [10,20,30,40,50]
sub = [20,30,40]
found = False
for i in range (len(arr)):
    if arr[i:i+len(sub)] == sub :
        found = True
        break

if found:
    print("Sublist Found")

else:
    print("Not Found")
arr= [10,20,30,40,50]
n = len(arr)
sub = [20,30,40]
m = len(sub)

for i in range(0,n-m+1):
    if arr[i:i+m] == sub:
        print("SUBLIST FOUND")
        break
else:
    print("NOT FOUND")
 """

##Question: Rotate a List to the Right by K Positions
##Write a Python program to rotate a list to the right by K positions
##using a loop.
##Example:
""" Input:
arr = [1, 2, 3, 4, 5]
k = 2
Output:
[4, 5, 1, 2, 3]
arr = [1, 2, 3, 4, 5]
k = 2 """



##Question: Sort a List in Ascending Order
##Write a Python program to sort the elements of a list in
##scending order without using the built-in sort() method.
##Example:
##Input:  [64, 34, 25, 12, 22, 11, 9]
##Output: [9, 11, 12, 22, 25, 34, 64]
""" arr = [64,34,25,12,22,11,9]
n  = len(arr)

for i in range(n):
    for j in range(n-1-i):
       
        if arr[j] > arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]

print(arr)
arr = [64,34,25,12,22,11,9]
n  = len(arr)

for i in range(n):
    for j in range(n-1-i):
        
        if arr[j] > arr[j+1]:
             arr[j],arr[j+1]= arr[j+1],arr[j]
print(arr) """

# ----------------------------------------------online practice session 4-------------------------------------------------

"""
Question: Find Duplicate Words in a Sentence

Find all words that appear more than once.
Ignore uppercase and lowercase differences.

Input:
"Python is easy and python is powerful and easy"

Output:
['python', 'is', 'easy', 'and']
"""
""" sen = "Python.is.easY.and.python.is.powerfuL.and.Easy"
sen = sen.lower()
print(sen)
words = []  """
# words = sen.split(" ")
# word =""

# for ch in sen:
#     if ch!=".":
#         word+=ch
#     else:
#         words.append(word)
#         word =""
# words.append(word)
# print(word)
# print(words)

# ['python', 'is', 'easy', 'and', 'python', 'is', 'powerful', 'and' ,'easy]
dup = []

""" for i in range(len(words)):
    count =0
    for j in range(len(words)):
        if words[i] == words[j]:
            count +=1
    if count>=2 and words[i] not in dup:
        dup.append(words[i])
print(dup)
     """

# ----------------------------------------------online practice session 5--------------------------------------------------
"""
Question: Group Words of a Sentence by Their Length

Given a sentence, group all unique words by their length into a
dictionary. Ignore uppercase and lowercase differences.

Example:
Input:  "Eat sleep code and repeat code and eat clean"
Output: {3: ['eat', 'and'], 5: ['sleep', 'clean'], 4: ['code'], 6: ['repeat']}
"""

"""sen = "Eat sleep code and repeat code and eat clean"
res = ""
ans = {}
words = sen.split(" ")
for word1  in words:
    l = len(word1)
    temp = []
    for word2 in words:
        if  len(word2) == l and word2 not in temp:
            temp.append(word2)
    ans[l] = temp
print(ans)"""


## logic behind .lower
"""for ch in sen:
    if  ord('a') <= ord(ch) <=ord('z'):
        res += chr(ord(ch)-32)
    else:
        res +=ch
print(res)"""
        
# ----------------------------------------------online practice session ends-------------------------------------------------

    
    
    
    
    