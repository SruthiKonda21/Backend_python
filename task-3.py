#PROBLEMS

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

 #according to above similar problem give me 30 questions only basic questions 
 # which only use datatypes, operators, conditional statements, double for loop,
 #  dont give pattern questions, without answers.

# 1. to find the largest number among three given numbers using conditional statements.
a=10
b=20
c=40
if (a >= b) and (a >= c):
    print(a,"->","a is largest number")
if(b >= c) and (b >= a):
    print(b,"->","b is largest number")
if(c >= a) and (c >= b):
    print(c,"->","c is largest number")

# 2. to find the smallest number among four given numbers.
a=10
b=20
c=30
d=40
if (a <= b) and (a <= c) and (a <= d):
    print(a,"->","a is smallest number")
if(b <= c) and (b <= a) and (b <= d):
    print(b,"->","b is smallest number")
if(c <= a) and (c <= b) and (c <= d):
    print(c,"->","c is smallest number")
if(d <= a) and (d <= b) and(d <= c):
    print(d,"->","d is smallest number")

# 3. to check whether a given number is even or odd.
nums=[1,2,3,4,5,6]
for i in range(len(nums)):
    if (nums[i]%2==0):
        print(nums[i],"->","is even")
    else:
        print(nums[i],"->","is odd")

# 4. to check whether a given number is positive, negative, or zero.
n=[-2,5,0,-6,9,]
for i in range(len(n)):
    if (n[i]>0):
        print(n[i],"->","is positive")
    elif (n[i]<0):
        print(n[i],"->","is negative")
    else:
        print(n[i],"->","is zero")

# 5. to check whether a given year is a leap year.
n=2024
if (n%400)==0:
    print("it is a leap year")
elif(n%100)==0:
    print("it is not a leap year")
elif(n%4)==0:
    print("it is a leap year")
else:
    print("it is not a leap year")

# 6. to find the largest of five numbers using a for loop.
nums = [ 9, 10, 20, 100, 32]
largest=nums[0]
for i in range(len(nums)):
    if nums[i]>=largest:
        largest=nums[i]
print(largest,"->","largest number ")

# 7. to find the smallest element in a given list using a for loop.
nums = [45, 12, 8, 90, 3, 25]
smallest=nums[0]
for i in range(len(nums)):
    if nums[i]<=smallest:
        smallest=nums[i]
print(smallest,"->","smallest number ")

# 8. to count how many even and odd numbers are present in a given list.
nums = [10, 15, 20, 25, 30, 35, 40, 45]
even=0
odd=0
count=0
for i in range(len(nums)):
    count=count+1
    if nums[i]%2==0:
        even=even+1
    else:
        odd=odd+1
print("even count: ",even)
print("odd count: ",odd)

# 9. to calculate the sum of all elements in a given list using a for loop.
nums = [10, 20, 30, 40, 50]
sum=0
for i in range(len(nums)):
    sum=sum+nums[i]
print("sum: ",sum)

# 10. to count how many numbers in a given list are greater than 50.
nums = [10, 60, 80, 25, 90, 45, 100, 30]
count=0
for i in range(len(nums)):
    if nums[i] > 50:
        count=count+1
print("greater number count: ",count)

# 11. to find the largest number in a list using two for loops.
nums = [6, 8, 1, 4, 9, 10, 20, 100, 32]
for i in range(len(nums)):
    count = 0
    for j in range(len(nums)):
        if nums[i] >= nums[j]:
            count = count + 1
    if count == len(nums):
        print(nums[i], "-> largest number")

# 12. to find the smallest number in a list using two for loops.
nums = [6, 8, 1, 4, 9, 10, 20, 100, 32]
for i in range(len(nums)):
    count = 0
    for j in range(len(nums)):
        if nums[i] <= nums[j]:
            count = count + 1
    if count == len(nums):
        print(nums[i], "-> smallest number")

# 13. to count the number of duplicate elements in a given list using two for loops.
nums = [10, 20, 10, 30, 20, 40, 10]
count = 0
for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[i] == nums[j] and j > i:
            count = count + 1
print("Duplicate: ", count)

# 14. to find how many times a particular number occurs in a list using two for loops.
nums = [10, 20, 10, 30, 20, 10]
for i in range(len(nums)):
    count = 0
    for j in range(len(nums)):
        if nums[i] == nums[j]:
            count = count + 1
    print(nums[i], "->", count, "times")


# nums = [10, 20, 10, 30, 20, 10]
# for i in range(len(nums)):
#     count = 0
#     found = 0
#     for j in range(len(nums)):
#         if nums[i] == nums[j]:
#             count = count + 1
#         if j < i and nums[i] == nums[j]:
#             found = 1
#     if found == 0:
#         print(nums[i], "->", count, "times")

# 15. to find all pairs of numbers in a list whose sum is equal to 10.
nums = [2, 4, 6, 8, 1, 9, 5, 5, 3, 7]
for i in range(len(nums)):
    for j in range(len(nums)):
        if i < j and nums[i] + nums[j] == 10: 
            print(nums[i],"+",nums[j])

# 16. to find all pairs of numbers in a list where the first number is greater than the second number.
nums = [10, 20, 5, 30, 15]
for i in range(len(nums)):
    for j in range(len(nums)):
        if (i != j) and nums[i]>nums[j]:
            print(nums[i],">",nums[j])

# 17. to count how many pairs of equal elements are present in a list.
nums = [10, 20, 10, 30, 20, 10]
count=0
for i in range(len(nums)):
    for j in range(len(nums)):
        if i<j and nums[i]==nums[j]:
            count=count+1
print("count: ",count)

# 18. to find all pairs of numbers whose difference is 5.
nums = [10, 15, 20, 25, 30, 35, 40]
for i in range(len(nums)):
    for j in range(len(nums)):
        if (i < j) and nums[j]-nums[i]==5:
            print(nums[i],"-",nums[j])

# 19. to check whether a list contains duplicate elements using two for loops.
nums = [10, 20, 30, 40, 20, 50]
count = 0
for i in range(len(nums)):
    for j in range(len(nums)):
        if i < j and nums[i] == nums[j]:
            count = count + 1
if count > 0:
    print("List contains duplicate elements")
else:
    print("List does not contain duplicate elements")

# 20. to find the second-largest number in a list using two for loops.
nums = [10, 40, 20, 50, 30, 50]
largest = 0
second_largest = 0
for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[i] > largest:
            second_largest = largest
            largest = nums[i]
        elif nums[i] < largest and nums[i] > second_largest:
            second_largest = nums[i]
print("second_largest: ",second_largest)

# 21. to find all numbers divisible by both 2 and 3 in a given list using two for loops.
nums = [10, 12, 15, 18, 20, 24, 30, 35, 36]
for i in range(len(nums)):
        for j in range(len(nums)):
            if j == 0:
                if nums[i]%2==0 and nums[i]%3==0:
                    print(nums[i],"divisible by both 2 and 3")
                #else:
                    #print(nums[i],"not divisible by both 2 and 3)

# 22. to count how many pairs of numbers have an even sum in a given list.
nums = [2, 3, 4, 5, 6]
count=0
for i in range (len(nums)):
    for j in range(len(nums)):
        if i < j and (nums[i] + nums[j]) % 2 == 0:
            count=count+1
print("sum: ",count)

# 23. to find all pairs of numbers whose product is greater than 100.
nums = [5, 10, 15, 20, 25, 30]
for i in range(len(nums)):
    for j in range(len(nums)):
        if i < j and nums[i] * nums[j] > 100: 
            print(nums[i],"*",nums[j])

# 24. to find all pairs of numbers where both numbers are odd.
nums = [2, 3, 4, 5, 6, 7, 9]
for i in range(len(nums)):
    for j in range(len(nums)):
        if i < j and (nums[i]%2)!=0 and nums[j]%2!=0:
            print(nums[i],nums[j])

# 25. to count how many elements in a list are greater than every element that comes after them.
nums = [10, 20, 15, 30, 25, 5]
count = 0
for i in range(len(nums)):
    temp = 0
    for j in range(i + 1, len(nums)):
        if nums[i] <= nums[j]:
            temp = temp + 1
    if temp == 0:
        count = count + 1
print("Count:", count)

# 26. to find the maximum difference between any two elements in a list using two for loops.
nums = [10, 25, 5, 40, 15]
diff=0
largest_diff = diff
for i in range (len(nums)):
    for j in range(len(nums)):
        diff = nums[j] - nums[i]
        if diff > largest_diff:
            largest_diff = diff
print("difference: ",largest_diff)

# 27. to find the number that occurs most frequently in a given list using two for loops.
nums = [10, 20, 10, 30, 20, 10, 40, 20, 10]
largest_count = 0
most_frequent = 0
for i in range(len(nums)):
    count = 0
    for j in range(len(nums)):
        if nums[i] == nums[j]:
            count = count + 1
    if count > largest_count:
        largest_count = count
        most_frequent = nums[i]
print("Most frequent number:", most_frequent)
print("Occurrences:", largest_count)

# 28. to find all unique pairs in a list whose sum is equal to a given target number.
nums = [2, 4, 6, 8, 10, 12, 14, 16, 18]
target = 20
for i in range (len(nums)):
    for j in range(len(nums)):
        if (i < j) and (nums[i]+nums[j])==target:
            print(nums[i], "+", nums[j])

# 29. to check whether two lists have at least one common element using two for loops.
num1 = [10, 20, 30, 40, 50]
num2 = [5, 15, 30, 45, 60]
for i in range (len(num1)):
    for j in range(len(num2)):
        if (num1[i]==num2[j]):
            print("common: ",num1[i])

# 30. to find the largest product of any two elements in a given list using two for loops.
nums = [2, 5, 10, 4, 8, 6]
largest_product = 0
product=0
for i in range (len(nums)):
    for j in range(len(nums)):
        if i<j :
            product = nums[i] * nums[j]
            if product > largest_product:
                largest_product = product
print("products: ",largest_product)
