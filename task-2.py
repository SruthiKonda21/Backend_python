# #  PROBLEMS
# nums2=[1,2,3,4,5,6,7,8,9,10]
# for i in range(len(nums2)):
#     if nums2[i]%2==0:
#         print(nums2[i],"is even")
#     else:
#         print(nums2[i],"is odd")

# name="madam"
# n=len(name)
# rev=" "
# for i in range(n-1,-1,-1):
#     rev=rev+name[i]
# print(rev)
# if (name==rev):
#     print(name,"is palindrome")
# else:
#     print(name,"is not a palindrome")
# # according to above similar problems give me 30 questions which only use datatypes,
# #  operators, conditional statements, single for loop, without answers.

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

# 11. to reverse a string using a single for loop.
name="hello"
n=len(name)
rev=" "
for i in range(n-1,-1,-1):
    rev=rev+name[i]
print(rev)

# 12. to check whether a given string is a palindrome.
name="hey"
n=len(name)
rev=""
for i in range(n-1,-1,-1):
    rev=rev+name[i]
print(rev)
if (name==rev):
    print(name,"is a palindrome")
else:
    print(name,"is not a palindrome")

# 13. to count the number of vowels in a given string.
name="sruthi"
count=0
for i in range(len(name)):
    if name[i] == "a":
        count=count+1
    if name[i]=="e":
        count = count + 1
    if name[i]=="i":
        count = count + 1
    if name[i]=="o":
        count = count + 1
    if name[i]=="u":
        count = count + 1
print("number of vowels:",count)

# name="sruthi"
# count=0
# for i in range(len(name)):
#     if name[i] == "a" or name[i] == "e" or name[i]=="i" or name[i]=="o" or name[i]=="u":
#         count=count+1
# print("number of vowels:",count)

# 14. to count the number of consonants in a string.
name="sruthi"
count=0
for i in range(len(name)):
    if name[i] != "a" and name[i] != "e" and name[i]!="i" and name[i]!="o" and name[i]!="u":
        count=count+1
print("number of consonants:",count)

# 15. to print each character in a string and check whether it is a vowel or consonant.
name="apple"
for i in range(len(name)):
    if name[i] == "a" or name[i] == "e" or name[i]=="i" or name[i]=="o" or name[i]=="u":
        print(name[i],"-","vowel")
    else:
        print(name[i],"-","consonant")

# 16. to count how many uppercase and lowercase letters are present in a string using ASCII comparisons.
name = "KoNda"
upper = 0
lower = 0
for i in range(len(name)):
    letter = name[i]
    if letter >= "A" and letter <= "Z":
        upper = upper + 1
    if letter >= "a" and letter <= "z":
        lower = lower + 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)

# 17. to calculate the sum of all digits in a number using a single for loop.
number=123456
number=str(number)
total=0
for i in range(len(number)):
    total = total + int(number[i])
print("Sum of digits:", total)      

# 18. to print each number from a list and check whether it is divisible by both 2 and 3.
num = [6, 10, 12, 15, 18, 20]
for i in range(len(num)):
    if num[i] % 2 == 0 and num[i] % 3 == 0:
        print(num[i], "is divisible by both 2 and 3")
    else:
        print(num[i], "is not divisible by both 2 and 3")

# 19. to count how many numbers in a list are divisible by 3 and 5.
num = [6, 10, 12, 15, 18, 20]
count = 0

for i in range(len(num)):
    if num[i] % 3 == 0 and num[i] % 5 == 0:
        count = count + 1
        print(num[i], "is divisible by both 3 and 5")
    else:
        print(num[i], "is not divisible by both 3 and 5")
print("Count of numbers divisible by 3 and 5:", count)

# 20. to check whether a given string starts and ends with the same character.
#name="sruthi"
name="radar"
if name[0]==name[len(name)-1]:
    print("yes, it starts and ends with the same character ")
else:
    print("no, it doesnt starts and ends with the same character")

# 21. to find the second-largest number in a list using a single for loop.
nums = [10, 50, 30, 80, 20]
largest = 0
second_largest = 0
for i in range(len(nums)):
    if nums[i]>=largest:
        second_largest=largest
        largest=nums[i]
    elif nums[i]>=second_largest:
        second_largest=nums[i]
print("second_largest:",second_largest)

# 22. to find the sum of all even numbers and the sum of all odd numbers separately.
nums = [10, 15, 20, 25, 30]
even=0
odd=0
for i in range(len(nums)):
    if nums[i]%2==0:
        even=even+nums[i]
    else:
        odd=odd+nums[i]
print("sum of even:",even)
print("sum of odd:",odd)

# 23. to count how many characters in a string are digits, alphabets, and special characters.
name = "Abc123@#"
alphabets=0
digits=0
special_characters=0
for i in range(len(name)):
    if name[i] >= "A" and name[i] <= "Z" or name[i] >= "a" and name[i] <= "z":
        alphabets = alphabets + 1
    elif name[i] >="0" and name[i] <="9":
        digits = digits+ 1
    else:
        special_characters = special_characters + 1
print("alphabets:",alphabets)
print("digits:",digits)
print("special_characters:",special_characters)

# 24. to print all numbers in a list that are greater than the average of the list.
nums = [10, 20, 30, 40, 50]
total=0
average=0
for i in range(len(nums)):
    total=total+nums[i]
average=total/len(nums)
for i in range(len(nums)):
    if nums[i] > average:
        print(nums[i])
print("average:",average)

# 25. to check whether each number in a list is a perfect square.
nums = [4, 9, 16, 20, 25]
for i in range(len(nums)):
    if nums[i]**(0.5)==int(nums[i]**0.5):
        print("it is a perfect square",nums[i])
    else:
        print("it is not a perfect square",nums[i])

# 26. to print the factorial of each number in a list using arithmetic logic and a single loop.
nums = [1, 2, 2, 3, 3, 3, 4]
for i in range(len(nums)):
    fact = 1
    num = nums[i]
    for j in range(1, num + 1):
        fact = fact * j
    print("factorial:", fact)

# 27. to check whether a given number is a prime number using a single for loop.
num = 2
count = 0
for i in range(1, num + 1):
    if num % i == 0:
        count = count + 1
if count == 2:
    print("It is a prime number")
else:
    print("It is not a prime number")

# 28. to find the difference between the sum of even numbers and the sum of odd numbers in a list.
nums = [10, 15, 20, 25, 30]
even = 0
odd = 0
for i in range(len(nums)):
    if (nums[i] % 2 == 0):
        even = even + nums[i]
    else:
        odd = odd + nums[i]
difference = even - odd
print("sum of Even:", even)
print("sum of Odd:", odd)
print("Difference:", difference)

# 29. to check whether two strings are reverse of each other using a single for loop.
name1 = "hello"
name2 = "olleh"
n = len(name1)
reverse = True
for i in range(n):
    if name1[i] != name2[n - 1 - i]:
        reverse = False
if reverse:
    print("Both strings are reverse of each other")
else:
    print("Both strings are not reverse of each other")

# 30. to find the frequency of a given character in a string without using built-in string methods.
name = "apple"
ch = "p"
count = 0
for i in range(len(name)):
    if name[i]==ch:
        count=count+1
print("count:",count)