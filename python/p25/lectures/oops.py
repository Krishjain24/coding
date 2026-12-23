##OOPS             
#Date=16/11/2026
##CLASS

##1. how to create a class:->
""" class <classname>: """
# class College:
#     ...

##Attributes and methods 
""" A variable defined inside a class is called attribute 
A function defined inside a class is called method """
# ex
""" class Animal:
    name ="lion" # attributes 
    print("how are you")
    for i in range(12):
        print("hell")
    def speak(): # method
        print("lion roars")
 """
## everything inside a class is initialized only a single time
##so that means  everyline inside the class is going to get executed  once

#2. accessing attributes and methods 
""" class students:
    name ="harsh"
    def details():
        print("hello his name is harsh")

print(name) # it is an attribute thats why it cant access
print(students.name) ## method to access attribute 
students.details() """ ##  to access methods

### OBJECTS 
""" if we call a class inside a variable, that variable become an object
ex:->"""
# class Animal:
#     name="harsh"

# obj = Animal() #here we created an object
# print(obj.name) ##

# -------------------------------------------------------------------------------------------------------------------------------
# date=17/11/26

""" object can also acccess the attributes and methods define inside a class """
""" when you call any method using an object ,your object location is passed """
# class Factory:
#     name= "puma"
#     def details(self):
#         print("hello this is the puma factory")

# a=Factory()
# print(a.name)
# a.details()  # TypeError: Factory.details() takes 0 positional arguments but 1 was given 
# #( this error comes when you dont use any parameter in method) 

##constructor  function 
""" a constructor functions is a type of dunder method that will be automatically called once you create an object
and it will alsi capture the location of your object in self """
# class Registration:
#     def __init__(self):
#         print(self)
#         print("how are you ")
#     print("hello")

# a=Registration()
# b=Registration()
# c=Registration()

# output
""" hello
<__main__.Registration object at 0x0000020C7CC88C20>
how are you 
<__main__.Registration object at 0x0000020C7CC68410>
how are you 
<__main__.Registration object at 0x0000020C7CC68690>
how are you  """
""" 
class Registration:
    def __init__(self,name,age,no,gender):
        self.name= name
        self.age=age
        self.no=no
        self.gender=gender
    print ("hello")

a=Registration("harsh",22,1234567,"M")
 """
# -------------------------------------------------------------------------------------------------------------------------------
## TYPES OF ATTRIBUTES 
"""There are 2 types of attributes one is class attributes and another one is a object/instances attributes"""
""" 1. class attributes 
2. instance/object attributes """


##TYPES OF METHODS
"""there are three types of methods
1. instance/object methods- when your object is targeting object location that method is known as instance method
2. class method->when your method is  targeting calss location that method is known as class method 
3.static method-> when you are not  targerting any location you will use a static method
"""

""" class Factory:
    location= "bhopal" # class attributes 

    def __init__(self,ingredients):
        self.ingredients= ingredients # instance/object attributes

    def details(self): # instance/object method 
        print(self.ingredients)

    @classmethod
    def factory_info(cls): #class method 
        print(f"factory is located in {cls.location}")

    @staticmethod
    def hello():
        print("hello this is a static method ")



obj= Factory("icecream")
obj.factory_info()
obj.hello() """

# ------------------------------------------------------------------------------------------------------------------------------
### PILLARS OF "OOPS"
## INHERITANCE 
""" there will be a parent class and a child class and the child class will inherit all the properties (attributes and method)
of parent class"""

""" class Factory:
    def __init__(self,milk,sugar):
        self.milk= milk
        self.sugar= sugar

    def quantity(self):
        print(f"Total quantity will be{(self.milk + self.sugar)/1.5}")

class Factory_Two(Factory):
    def __init__(self,milk,sugar,flavour):
        super().__init__(milk,sugar)
        self.flavour = flavour

    def quantity(self):
        super().quantity() 
        print(f"your flavour is {self.flavour}")

akarsh=Factory(10,4)
yash=Factory_Two(20,7,"vanilla")

akarsh.quantity()
yash.quantity()
 """

##TYPES OF INHERITANCE

#1. Multilevel inheritance


""" class Animal:
    def __init__(self,species):
        self.species =species

    def details(self):
        print(f"you are a animal and your species is {self.species}")

class Human(Animal):
    ...

class Robots(Human):
    ...

obj = Robots() """

#2. multiple inheritance
""" 
class Animal:
    a=12
    def __init__(self,name):
        self.name =name

    def hello():
        print("hello")


class Human:
    b=23
    def __init__(self,age):
        self.age =age

    def Hello(self):
        print("how are you")

class Robot(Animal,Human):
    def __init__(self, name,age):
        Animal.__init__(self,name)
        Human.__init__(self, age)

obj = Robot("chitti",1)
obj.hello()
print(obj.name)
print(obj.age)
 """
###-------------------------------------------------POLYMORPHISM-------------------------------------------------------------
##METHOD OVERRIDING-> 
"""method overriding happens when you are applying inheritance and in both parent and child class you have same
 method name so child class method overrides the parent class method and the object of  clild cannot access the parent class method"""
""" class Animal:
    def __init__(self,name,age):
        self.name= name
        self.age=age


    def details(self):
        return f"your details are {self.name}, {self.age}"

class Human(Animal):
    def __init__(self, name, age,number):
        super().__init__(name, age)
        self.number=number

    def details(self):
        print(super().details())
        print(self.number)

obj= Human("Human",24,123456789)
obj.details() """


#-----------------------------------------------ENCAPSULATION---------------------------------------------------------------
""" class student:
    def __init__(self):
        self.a= "gfd" #public attributes
        self._b=2345 #protected attrubites
        self.name= "jhgfd" #private atttributes

    def show_attributes(self):  #getter method-> method use to access private method
        print(self.name) 

    def change_attributes(self,name): #setter method-> 
        self.__name=name

    def __secret(self):
        print("this is private mathod")

    def show_method(self):
        self.__secret()



obj=student()
print(obj.a)
print(obj._b)
print(obj.__c)


obj.change_attributes("nyc")
obj.show_attributes()

obj=student() """

#---------------------------------------ABSTRACTION-------------------------------------------------------------------------
""" from abc import ABC,abstractmethod
class Template(ABC): #abstract base class /template method 

    @abstractmethod 
    def show(self):
        pass

    def display(self):
        print("this is template class")

class base(Template):
    def show(self):
        print("this is base class")

obj=base()
obj.show()
obj.display() """
""" 
from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

    def show(self):
        print("this is payment class...")

class UPI(Payment):
    def pay(self,amount):
        self.amount=amount
        print(f"payment by card{self.amount}")

class Card(Payment):
    def pay(self,amount):
        self.amount=amount
        print(f"payed by card{self.amount}")


obj=UPI()
obj2=Card()

obj2.pay(1000)
obj2.show()
 """
# -------------------------------------------------------------------------------------------------------------------------
 