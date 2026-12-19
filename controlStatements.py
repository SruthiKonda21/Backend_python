# Control Statements

# 1. Decision Making Statements
# 1. if
# 2. if - else
# 3. if - elif - else

# age=20
# if age>=18:
#     print("eligible to vote")
# else:
#     print("not eligible to vote")

# marks=65
# if marks>=90:
#     print("A+")
# elif marks>=80:
#     print("A")
# elif marks>=70:
#     print("B")
# elif marks>=60:
#     print("C")
# elif marks>=50:
#     print("D")
# elif marks>=40:
#     print("E")
# else: 
#     print("Fail")

# nums=[10,20,30,40,50,60]
# for loop
# for i in range(11):
#     print(i)

# Sum of nums
# nums=[10,20,30,40,50,60]
# sum=0
# for i in range(len(nums)):
#     sum=sum+nums[i]
# print(sum)

# to find even or odd from list
# nums2=[1,2,3,4,5,6,7,8,9,10]
# for i in range(len(nums2)):
#     if nums2[i]%2==0:
#         print(nums2[i],"is even")
#     else:
#         print(nums2[i],"is odd")

# num=42
# if(num%2==0):
#     print("even")
# else:
#     print("odd")

# name="karthik"
# n=len(name)
# for i in range(n-1,-1,-1):
#     print(i, " -> ", name[i])

# to find palindrome
# name="bob"
# n=len(name)
# rev=""
# for i in range(n-1,-1,-1):
#     rev=rev+name[i]
# print(rev)
# if(name==rev):
#     print(name, "is palindrome")
# else:   
#     print(name, "is not palindrome")

#################################################
# While loop
# print("while loop")
# i=0
# while i<5:
#     print(i)
#     i+=1

# match condition
# print("match condition")
# option=3
# match option:
#     case 1:
#         print("to change telugu")
#     case 2:
#         print("to change hindi")
#     case 3:
#         print("to change english")
#     case 4:
#         print("to change kanada")
#     case 5:
#         print("to change tamil")
#     case _:
#         print("please enter valid input")

# match condition 
#find a and b
# a=10
# b=20
# c=int(input("enter 1.add 2.sub 3.mul 4.div 5.mod 6.exp"))
# match c:
#     case 1:
#         print("add:",(a+b))
#     case 2:
#         print("sub",(a-b))
#     case 3:
#         print("mul",(a*b))
#     case 4:
#         print("div:",(a/b))
#     case 5:
#         print("mod",(a%b))
#     case 6:
#         print("exp",(a**b))

# sum of digits
# num=int(input("enter a number"))
# total=0
# while num>0:
#     digit=num%10
#     total=total+digit
#     num=num//10
# print("sum of digits:",total)

# write a factorial number of given number 5
#import math
#print(math.factorial(5))

# num=int(input("enter a number: "))
# fact=1
# for i in range(1, num+1):
#     fact=fact*i
# print("factorial:",fact)

# fibonacci series
# n=int(input("enter number of"))
# a,b=0,1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a,b=b,c
#############################################

#for loop
# while loop

#for loop
#nums=[10,20,30,40,50,60,70,80]
# print(nums[0])
# print(nums[1])
# print(nums[2])
# print(nums[3])
# print(nums[4])
# print(nums[5])
# print(nums[6])
# print(nums[7])

# for i in range(len(nums)):
#     print(nums[i])

#even odd
# nums=[5,4,8,1,3,9,2,10,6,7]
# for i in range(len(nums)):
#     #print(nums[i])
#     if nums[i]%2==0:
#         print(nums[i],"is even")
#     else:
#         print(nums[i],"is odd")

#reverse for loop
# user="sruthi"
# for i in range(4,-1,-1):
#     print(i,"->",user[i])
# #palindrome
# user="mam"
# for i in range(2,-1,-1):
#     print(i,"->",user[i])

# user="hello"
# ans=""
# for i in range(4,-1,-1):
#     ch=user[i]
#     ans=ans+ch
#     print(ch)

# #rev
# user="hello"
# rev=""
# for i in range(4,-1,-1):
#     ch=user[i]
#     rev=rev+ch
# print(rev)
# if user==rev:
#     print("yes it is palindrome")
# else:
#     print("it is not a palindrome")

# user="madam"
# rev=""
# for i in range(len(user)-1,-1,-1):
#     ch=user[i]
#     rev=rev+ch
# print(rev)
# if user==rev:
#     print("yes it is palindrome")
# else:
#     print("it is not a palindrome")

# double for loop or nested
# for i in range(3): #outer for loop
#     for j in range(5): #inner for loop
#         print(i,"->",j)

# finding highest number in a list
# nums=[6,8,1,4,9,10,20,100,32,56,76,23,54,1]
# n=len(nums)
# print(n)
# max=nums[0]
# for i in range(n):
#     for j in range(n-1):
#         #print(nums[i],"->",nums[j])
#         if(nums[j]>=max):
#             max=nums[j]
#             #break
# print(max)

#break statement
nums=1,2,3,4,5,6,7,8,9,10
for i in range(len(nums)):
    print(nums[i])
    if nums[i]==5:
        break
