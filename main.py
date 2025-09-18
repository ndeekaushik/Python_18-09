# # # hello it is comment 124

# # """
# # hello 
# # this is 
# # multi line Dock string
# # """

# # print("Hello Rohit Welcome!!")

# # RohitKaushik = "Name " # Pascal
# # rohitKaushik= "name2" # camel 

# # rohit_kaushik ="name3"


# # a=112
# # b=1.8768176
# # c=5/2
# # d= 7+45j

# # print(type(a))
# # print(type(b))
# # print(type(c))
# # print(type(d))

# # e="jhgsdjhsdjasdhasd"
# # f='nsahsvfuq2ehvqw'

# # print(type(e))
# # print(type(f))


# # b=True
# # print(type(b))

# # emoji="😂"
# # print(ord(emoji))

# # a=128513
# # print(chr(a))


# # #  String indexing

# # a="Sher"

# # print(a[-1],a[3])

# # # String Slicing

# # a="Sher Coders"

# # # print(a[start:stop:step])

# # print(a[0:4:1])

# # print(a[5::1])

# # a=str(12)
# # a="12"

# # print(int(a))


# # print(type(a))
# # print(a)

# # a=0

# # print(bool(a))

# # # falsy values --> false , 0, 0.0 , "" , [] , () , {}

# # a=12

# # print(type(12/3))

# # name="Rohit"

# # print("Hello my name is", name, "and my age is")   # one way 

# # print(f"my name is {name} and my age is ")  # formatted string f"""

# # age= int (input("Hello what is your age"))
# # print (age)

# # # Accept number from the user 

# # a= int(input("Enter a number "))

# # age= int(input("Enter age of the user "))
# # print(f"age of t euser is {age}")

# #  Airthmatic operation + ,- , *, / , // ,**,%

# a=2111
# b=100

# print(a+b)
# print(a-b)
# print(a*b)
# print(b/a)
# print(b//a)
# print(b%a)
# print(a**b)

# # BODMAS

# # print(12+4/2)

# # Assignment operator

# # a=24

# # Compound assignmnet operators

# a=20

# a+=20

# a+=40

# a+=60
# print(a)

# a-=60
# print(a)

# a//=60
# print(a)

# # Comparision operators < > <= >= == != ( always boolean)

# a=12
# b=12

# print(a==b)
# print(a!=b)
# print(a<b)
# print(a>b)

# print(45 > 89)

# print(ord("a"))
# print(ord("A"))

# print("A" > "a")

# print("ab" > "AB")  # we can compare the string as well

# print ("A" > chr(23))

# # Logical operators

# print( 123>100 and 34==21 and 34==34 )   # and -> True if all comparisions are True

# #OR --> Koi bhi ek True then result is True

# print ( 123>100 or 34==21 or 34==34 )

# print ( 123>100 or 34!=21 and  34!=34 )


# precedence -> not > and > or

# Answer True and Fals
# print(126 > 130 )  # False   
# print((456 == 456) != (235 == 236)) # True
# print(12 < 10 or 45 == 56 or 69 > 70 or 15 != 13) # True
# print(True and bool(0)) #False

# If Else

# Q1. Accept two numbers and print the greatest between them.

# a= float(input("Enter first number a "))
# b=float(input("Enter the second number b "))

# if (a>b):
#   print(f"{a} is greater then {b}")

# elif (b>a):
#   print(f"{b} is greater than {a}")  
# else:
#   print("Both numbers are same")  
# Q2. Accept the gender from the user as char and print the
# respective greeting message
# Ex - Good Morning Sir (on the basis of gender)

# gender=input("Enter your Gender for ex Write M/F").strip()

# if (gender=="M" or gender=='m'):
#   print(f"Good morning sir")
# elif ( gender=="F" or gender=='f'):
#   print(f"Good morning mam")
# else:
#   print(f"Please enter valid character")    
# Q3. Accept an integer and check whether it is an even number
# or odd.

# num=float(input("Enter any number to check wheather its odd or even"))

# if ((num%2)==0):
#   print("Entered number is even")
# else:
#   print("Entered number is odd")  
# Q4. Accept name and age from the user. Check if the user is a
# valid voter or not.

# name=input("Enter your name")
# age=float(input("Enter your age"))
# if (age>=18):
#   print(f"Hello {name} you are a valid voter")
# else:
#   print(f"Hello {name} you are not a valid voter")  

# Ex- “hello shery you are a valid voter”
# Q5. Accept a year and check if it a leap year or not (google to
# find out what is a leap year)

# year=int(input(("Enter the Year")))

# if (year%400==0 or (year%4==0 and year%100 !=0)):
#   print(f"year {year} is leap year")
# else:
#   print(f"year {year} is not a leap year")



# If- elif ladder

# You cna also create if elif ladder using multiple conditions of
# elif.j
# @ For understanding solve this questionj
# @ take the input of temperature in celsiusX
# @ Below 0°C → "Freezing Cold b
# @ 0°C to 10°C → "Very Cold b
# @ 10°C to 20°C → "Cold b
# @ 20°C to 30°C → "Pleasant b
# @ 30°C to 40°C → "Hot b
# @ Above 40°C → "Very Hot "

# temp=float(input(("Enter the temprature of your room")))

# if ( temp < 0 and temp <=10 ):
#   print("Freezing cold 🥶⛄")
# elif (temp> 10 and temp<=20):
#   print("cold 😷")
# elif(temp>20 and temp<=30):
#   print("Pleasant 🤞😊🤌")
# elif(temp>30 and temp<=40):
#   print("Hot 🥵")
# else:
#   print("Very Hot 🔥")      

# For loop

# range( start,stop, steps)

# a= range(1,11,1)

# for i in a:
#   print(i)

# 20 to 50
# for i in range(20,51,1):
#   print(i)

# 16 to 1  

# for i in range(16,0,-1):
#   print(i)

# -3 to -15 

# for i in range(-3,-16,-1):
#   print


# print table of 5 

# print("Table of 5 is: ")
# for i in range(1,11,1):
#   print(5*i)


# a= int(input("Which table you want"))

# for i in range(a,(10*a)+1,a):
#   print(i)

# Loops in string

# anyString= input("Enter any string: ")

# len_of_string = len(anyString)  # len(any_string) to calculate lenth of the string

# for i in range(len_of_string):
#   print(anyString[i])


# string=input("Enter any string").strip()

# for i in string:
#   print(i)


# Break Continue else

# for i in range(1,21):
#   print(i)
#   break


# for i in range(1,21):
#   if (i==15):
#     break
#   else:
#     print(i)

# for i in range(1,21):
#   if (i==15):
#     continue
#   else:
#     print(i)    


# for i in range(1,21):
#   if(i==15):
#     print("Break is executed")
#     break
#   print(i)

# else:
#   print("Break statement is not executed")  


# for i in range(1,21):
#   if(i==56):
#     print("Break is executed")
#     break
#   print(i)

# else:
#   print("Break statement is not executed")  

# - Accept an integer and Print hello world n times

# n=int(input("Enter any number"))

# for i in range(n):
#   print("Hello World!!")
# # - Print natural number up to n

# n= int(input("Enter any number"))

# for i in range(1,n+1):
#   print(i)
# # - Reverse for loop. Print n to 1

# n= int(input("Enter any number "))

# for i in range(n,0,-1):
#   print(i)
# # - Take a number as input and print its table
# n=int(input("Enter any number "))

# for i in range(n,(n*10)+1,n):
#   print(i)
# - Sum up to n terms

# n=int(input("Enter ay number "))
# total=0

# for i in range(1,n+1):
#   total=total+i
# print(f"sum is {total}")

# # - Factorial of a number

# n= int(input("Enter any number "))
# fact=1

# for i in range(n,1,-1):
#   fact=fact*i

# print(f"factorail of number is {fact}")

# # - Print the sum of all even & odd numbers in a range
# # separately
# n= int(input("enter any number "))

# sum_odd=0
# sum_even=0

# for i in range(n+1):
#   if(i%2==0):
#     sum_even+=i
#   else:
#     sum_odd+=i

# print(f"sum of odd number is {sum_odd} and sum of even number is {sum_even}")      

# # - Print all the factors of a number

# n= int(input("Enter any number "))

# for i in range (1,n+1):
#   if(n%i==0):
#     print(i)

# # - Accept a number and check if it a perfect number or not.

# n=int(input("Enter any number "))
# sum=0

# for i in range(1,n):
#   if(n%i==0):
#     sum=sum+i
# if (sum==n):
#   print("Its a perfect number")
# else:
#   print("Its not a perfect number ") 


# # A number whose sum of factors is equal to the number itself
# # Ex - 6 = 1, 2, 3 = 
# # - Check wether the number is prime or not

# n=int(input("Enter any number "))

# if n<=1:
#   print("Entered number is not prime")
# else:
#   for i in range(2,n):
#     if(n%i==0):
#       print("number is not prime")
#       break
#   else:
#     print("Entered number is prime")



# # - Reverse a string without using in build functions.4

# text=input("Enter any string ")

# len_of_text=len(text)

# print(text[len_of_text-1::-1])

# # - Check string is Pallindrome or not

# text=input("Enter any string ")

# len_of_text=len(text)

# lower_text=text.lower()

# reversed_string=lower_text[len_of_text-1::-1]

# if lower_text==reversed_string:
#   print("It is palindrome")
# else:
#   print("It is not palindrome")

# # - Count all letters, digits, and special symbols from a given
# # string
# # Given: str1 = "P@#yn26at^&i5ve"
# # Expected Outcome:
# # Total counts of chars, digits, and symbols
# # Chars = 8
# # Digits = 3
# # Symbol = 4

# str1= input("Enter any string with multiple characters, digits, spaces and symbols ")

# chars=0
# digits=0
# symbols=0
# spaces=0

# for i in str1:
#   if i.isalpha():
#     chars+=1
#   elif i.isdigit():
#     digits+=1
#   elif i.isspace():
#     spaces+=1
#   else:
#     symbols+=1

# print(f"\nletters count is: {chars}\n digits count is: {digits}\n spaces count is: {spaces} \n symbols count is: {symbols} ")
# print(f"digits count is: {digits}")
# print(f"spaces count is: {spaces}")
# print(f"symbols count is: {symbols}")


# While Loop

# while condition:
#   #code executes 
#   increament/decreament

# a=1

# while a<=30:
#   print(a)
#   a+=1

# Separate each digit of a number and print it on the new line

# n=int(input("Enter any number "))

# while n>=1:
#   n%=10
#   print(n)
#   n-=1
#  Accept a number and print its reverse

# num=int(input("Enter a number"))
# a=""

# while num>0:
#   num1=num%10
#   a+=str(num1)
#   num//=10

# print(int(a))


#  Accept a number and check if it is a pallindromic number (If
# number and its reverse are equal?

# num=int(input("Enter a number"))
# num2=num
# a=""

# while num>0:
#   num1=num%10
#   a+=str(num1)
#   num//=10

# if int(a)==num2:
#   print("number is palindromic ")
# else:
#   print("Its not palindromic")  


#  Create a random number guessing game with python.

# import random   # imported rndom library

# num=random.randint(1,11)   # both 1 and 11 are inclusive


# tries=0

# while True:
#   guess=int(input("Guess the number from 1 to 10 "))
#   if num==guess:
#     tries+=1
#     print(f"Yo are Right and you took {tries} tries ")
#     break
#   elif num>guess:
#     tries+=1
#     print("guess little up ")
#   elif num<guess:
#     tries+=1
#     print("Guess little lower ")
#   else:
#     print("You are wrong ")  


# Games on Random Library 


# 1. Game 1 – Dice Rolling (randint())

# Requirement: Ek dice (1–6) roll hoga.

# Har roll ke baad user se poochho "Roll again? (y/n)".

# Jab tak user y bole, dice roll hota rahe.

# Stop when user enters n.

# import random

# right= random.randint(1,6)

# permission=input("🎲 Do you want to Roll ? (y/n) ").strip().lower()

# if permission=='y':
#   roll_count = 1
#   print("Congratulations you have entered the game")
#   print(f"here is your result:{roll_count} --> {random.randint(1,6)}")
#   while True:
#     user_input=input("Roll again ? (y/n) ").strip().lower()
#     if user_input=="y":
#      roll_count+=1
#      print(f"Roll: {roll_count} -> {random.randint(1,6)}")
#     elif user_input=="n":
#      print(f"Its Stopped thanks for playing you rolled {roll_count} times")
#      break
#     else:
#      print("Enter the correct input")
# else:
#  print("No issues, Thanks")     


# Functions: Bloack of code that can be executed by calling a function.
# built in function like print(), input(), len()

# ex: print("Hello how are you")

# def hello_function():
#   print("This is a Hello Function,")

# hello_function()

# def sum(a,b,c,d,e):   # here a, b,c,d,e are parameters ( variables listed inside the function)
#   print(f"The sum of yur number is {a+b+c+d+e}")

# sum(1,2,3,4,5)  # 1,2,3,4,5 are arguements
# sum(2,3,4,5,6)


# def greet(name):
#   print(f"Hello {name}") 

# greet("Rohit kaushik")

# def mul(a,b):
#   print(a*b)

# mul(12,11)

# position arguement

# def add(a,b):
#   print(a+b)

# add(1,2)

#keyword arguement

# def greet(name,age):
#   print(f"Hello {name} your age is {age}")

# greet (age=26,name="Rohit")     # age, name are keywords here

#Default arguement

# def mul_of_10(a,b=10):    # non-default param must be first come ( order is imp here) a= non-fault, b= default
#   print(f"multiplication is {a*b}")

# mul_of_10(4,4)

# check if the string is palindrome or not

# def palindrome(string):
  
#   string1=string
  
#   string=string.strip().lower()
  
#   revered_string=""

#   len_of_string=len(string)

#   while len_of_string>0:
#     revered_string+=string[len_of_string-1]
#     len_of_string-=1

#   if string==revered_string:
#     print(f"{string1} is palindrome")
#   else:
#     print(f"{ string1} is not palindrome")  
   
# palindrome("aDaaa")
# palindrome("NaMan")      
# palindrome("AlLA")      
# palindrome("BOb")

# def hello():
#   print("Hello how are you")

# hello()    

# use of return : It just return the value of the function to where we called it, it will not show unless we use print function to print the output.

# def hello():
#   return "Hello how are you"    

# hello()

# Data Structures

# print(hello())

a=[1,2,15,16,17]

# Traversing of list 
# # 1. using index

# for i in range(len(a)):
#   print(a[i])

# # 2. Directly values

# for i in a:
#   print(i)  

