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

# to find palindrom
# name="bob"
# n=len(name)
# rev=""
# for i in range(n-1,-1,-1):
#     rev=rev+name[i]
# print(rev)
# if(name==rev):
#     print(name, "is palindrom")
# else:   
#     print(name, "is not palindrom")


#  PROBLEMS
# 1. to find positive and negative numbers.
n=[1,-1,2,-2,3,-3]
for i in range(len(n)):
    if (n[i]>0):
        print(n[i], "->","positive")
    elif(n[i]<0):
        print(n[i], "->","negative")

# 2. to find odd or even numbers.
nums=[10,15,20,25,30,35]
for i in range(len(nums)):
    if (nums[i]%2==0):
        print(nums[i],"is even")
    else:
        print(nums[i],"is odd")

# 3. to print numbers  from a list that are greater than 50.
nums=[10,60,45,80,25,100,30]
for i in range(len(nums)):
    if (nums[i]>50):
        print(nums[i],">50")

# 4. to check whether each number in a list is divisible by 5 or not.
nums=[10, 13, 25, 32, 45, 51, 60]
for i in range(len(nums)):
    if(nums[i]%5==0):
        print(nums[i],"is divisible by 5")
    else:
        print(nums[i],"not divisible by 5")

# 5. to print whether each number in a list is zero, positive, or negative.
n=[10,-20,0,30,-40]
for i in range(len(n)):
    if (n[i]>0):
        print(n[i], "is positive")
    elif(n[i]<0):
        print(n[i], "is negative")
    else:
        print(n[i],"is zero")

# 6. to count how many even and odd numbers are present in a list.
nums = [10,15,20,25,30,35]
even_count = 0
odd_count = 0
for i in range(len(nums)):
    if (nums[i] % 2 == 0):
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1
print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)

# 7. to find the sum of all numbers in a list using a single for loop.
nums=[1,2,3,4,5,6]
sum=0
for i in range(len(nums)):
    sum=sum+nums[i]
print("sum:",sum)

# 8. to find the largest number in a list using a single for loop.
nums = [1, 50, 2, 60, 3, 70]
largest_number=nums[0]
for i in range(len(nums)):
    if(nums[i]>largest_number):
        largest_number=nums[i]
print("largest_number:",largest_number)

# 9. to find the smallest number in a list using a single for loop.
nums = [1, 50, 2, 60, 3, 70]
smallest_number=nums[0]
for i in range(len(nums)):
    if(nums[i]<smallest_number):
        smallest_number=nums[i]
print("smallest_number:",smallest_number)

# 10. to print each character in a string along with its index.
name="sruthi"
n=len(name)
for i in range(n):
    print(i,"->",name[i])

