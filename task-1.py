# PROBLEMS

# if(num%2==0):
#      print("even")
#  else:
#      print("odd")
# similar to above problem give me some more similar problems which only use datatypes, 
# operators and conditional statements. give me 10-15 questions without answers.
    
# 1. positive , negative or zero
# n = int(input("Enter a numbers: "))
# if (n>0):
#     print(n,"->","positive")
# elif(n<0):
#     print(n,"->","negative")
# else:
#     print(n,"->","zero")

# 2. greater number
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# if(a>b):
#     print(a,"->","greater number")
# elif(a<b):
#     print(b,"->","greater number")
# else:
#     print("->","both are equal")

# 3. age 
# age=int(input("enter age: "))
# if(age>=18):
#     print("Eligible to vote")
# else:
#     print("not eligible to vote")

# 4. divisible by 5
# n=int(input("enter number: "))
# if (n%5)==0:
#     print(n, "divisible by 5")
# else:
#     print(n,"not divisible by 5")

# 5. smallest of two numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# if(a<b):
#     print(a,"->","smallest number")
# elif(a>b):
#     print(b,"->","smallest number")
# else:
#     print("->","both are equal")

# 6. largest  of three numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("enter third number: "))
# if a == b == c:
#     print("All are equal")
# elif(a> b and a>c):
#     print(a,"->","largest number")
# elif(b > a and b> c):
#     print(b,"->","largest number")
# else:
#     print(c,"->","largest number")

# 7. leap year
# n=int(input("enter number: "))
# if (n%400)==0:
#     print("it is a leap year")
# elif(n%100)==0:
#     print("it is not a leap year")
# elif(n%4)==0:
#     print("it is a leap year")
# else:
#     print("it is not a leap year")

# 8. vowels and consonants
# n = input("enter alphabet:")
# if n == "a" or n == "e" or n == "i" or n == "o" or n == "u" :
#     print(n,"it is a vowel")
# else:
#     print(n,"it is a consonant")

# 9. Voting and Driving Eligibility
# n=int(input("enter number: "))
# if (n>=18):
#     print("eligible to vote")
#     print("eligible for driving")
# else:
#     print("not elibible")

# 10. number range
# n=int(input("enter numbers: "))
# if (n<=10) and (n>=1):
#     print("between 1 and 10")
# elif (n<=20) and (n>=11):
#     print("between 11 and 20")
# elif (n<=30) and (n>=21):
#     print("between 21 and 30")
# else:
#     print("out side the range")

# 11. simple calculator
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = input("Enter operator (+, -, *, /): ")
# if c == "+":
#     print("Result:", a + b)
# elif c == "-":
#     print("Result:", a - b)
# elif c == "*":
#     print("Result:", a * b)
# elif c == "/":
#     if b != 0:
#         print("Result:", a / b)
#     else:
#         print("Cannot divide by zero")
# else:
#     print("Invalid operator")

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter 1.add 2.sub 3.mul 4.div: "))
# match c:
#     case 1:
#         print("Result:", a + b)
#     case 2:
#         print("Result:", a - b)
#     case 3:
#         print("Result:", a * b)
#     case 4:
#         if b != 0:
#             print("Result:", a / b)
#         else:
#             print("Cannot divide by zero")
#     case _:
#         print("Invalid operator")

# 12. Grade Calculator
# marks=int(input("enter marks: "))
# if marks>=90 and marks<=100:
#     print("A")
# elif marks>=80 and marks<=89:
#     print("B")
# elif marks>=70 and marks<=79:
#     print("C")
# elif marks>=60 and marks<=69:
#     print("D")
# elif marks>=0 and marks<60:
#     print("fail")
# else: 
#     print("invalid marks")

# 13. Check Triangle
# angle_1=int(input("enter angle_1: "))
# angle_2=int(input("enter angle_2: "))
# angle_3=int(input("enter angle_3: "))
# angle=angle_1+angle_2+angle_3
# if (angle_1>0 and angle_2>0 and angle_3>0 and angle==180):
#     print("Valid triangle")
# else:
#     print("Invalid triangle")

# 14. Login Validation.
# username=input("enter username: ")
# password=int(input("enter password: "))
# if (username=="admin") and (password==12345):
#     print("login successful")
# else:
#     print("invalid username or password")

# 15. Electricity Bill Calculator
units = int(input("Enter units: "))
rate = 0
if units >= 0 and units <= 100:
    rate = 2
elif units >= 101 and units <= 200:
    rate = 3
elif units >= 201 and units <= 300:
    rate = 5
elif units > 300:
    rate = 7
else:
    print("Invalid units")
if units >= 0:
    bill = units * rate
    print("Electricity bill:", bill)
