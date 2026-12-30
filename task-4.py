# # function to find even or odd
# def evenOrodd(n):
#     if n%2==0:
#         #print(n,"is even")
#         return n,"is even"
#     else:
#         #print(n,"is odd")
#         return n,"is odd"
# result1=evenOrodd(56)
# print(result1)
# #evenOrodd(24)
# #evenOrodd(29)
# similar to above code give me 30 similar question which use functions, conditional,
# loops, without answers.

# # 1. Positive or Negative Number
# def postiveOrNegative(n):
#     if n>0:
#         return n,"is Positive"
#     elif n<0:
#         return n,"is Negative"
#     else:
#         return n,"is Zero"
# result1=postiveOrNegative(10)
# result2=postiveOrNegative(-8)
# result3=postiveOrNegative(0)
# print(result1)
# print(result2)
# print(result3)

# # 2. Find the Largest of Two Numbers
# def largestOfTwo(a, b):
#     if a>b:
#         return a,"is greater"
#     elif b>a:
#         return b,"is greater"
#     else:
#         return a,b, "both are equal"
# result1=largestOfTwo(10,20)
# result2=largestOfTwo(30,20)
# result3=largestOfTwo(10,10)
# print(result1)
# print(result2)
# print(result3)

# # 3. Find the Largest of Three Numbers
# def largestOfThree(a, b, c):
#     if a>b and a>c:
#         return a,"is greater"
#     elif b>a and b>c:
#         return b,"is greater"
#     elif c>a and c>b:
#         return c,"is greater"
#     elif a==b and b==c:
#         return a, b, c, "All three are equal"
#     else:
#         return "Some numbers are equal"
# result1=largestOfThree(30,20,10)
# result2=largestOfThree(40,60,50)
# result3=largestOfThree(70,80,90)
# result4=largestOfThree(100,100,100)
# result5=largestOfThree(10, 10, 20)
# print(result1)
# print(result2)
# print(result3)
# print(result4)
# print(result5)

# # 4. Check Voting Eligibility
# def votingEligibility(age):
#     if age>=18:
#         return age,"eligible to vote"
#     elif age<18 and age>0:
#         return age,"not eligible to vote"
#     else:
#         return age,"Invalid age"
# result1=votingEligibility(25)
# result2=votingEligibility(15)
# result3=votingEligibility(18)
# result4=votingEligibility(-5)
# print(result1)
# print(result2)
# print(result3)
# print(result4)

# # 5. Check Leap Year
# def leapYear(year):
#     if year%400==0:
#         return year,"leap year"
#     elif year%100==0:
#         return year,"not a leap year"
#     elif year%4==0:
#         return year,"leap year"
#     else:
#         return year,"not a leap year"
# result1=leapYear(2024)
# result2=leapYear(2023)
# result3=leapYear(2000)
# result4=leapYear(1900)
# print(result1)
# print(result2)
# print(result3)
# print(result4)

# # 6. Check Divisibility by 5
# def divisibleByFive(n):
#     if n%5==0:
#         return n,"is divisible by 5"
#     else:
#         return n,"is not divisible by 5"
# result1=divisibleByFive(25)
# result2=divisibleByFive(32)
# result3=divisibleByFive(100)
# result4=divisibleByFive(7)
# print(result1)
# print(result2)
# print(result3)
# print(result4)

# # 7. Check Divisibility by Both 5 and 11
# def divisibleByFiveAndEleven(n):
#     if n%5==0 and n%11==0:
#         return n, "Divisible by both 5 and 11"
#     else:
#         return n, "Not divisible by both 5 and 11"
# result1=divisibleByFiveAndEleven(55)
# result2=divisibleByFiveAndEleven(25)
# result3=divisibleByFiveAndEleven(110)
# result4=divisibleByFiveAndEleven(33)
# print(result1)
# print(result2)
# print(result3)
# print(result4)

# # 8. Grade Calculator
# def studentGrade(marks):
#     if marks>=90:
#         return marks,"grade A"
#     elif marks>=80:
#         return marks,"grade B"
#     elif marks>=70:
#         return marks,"grade C"
#     elif marks>=60:
#         return marks,"grade D"
#     else:
#         return marks,"fail"
# result1=studentGrade(95)
# result2=studentGrade(85)
# result3=studentGrade(75)
# result4=studentGrade(65)
# result5=studentGrade(40)
# print(result1)
# print(result2)
# print(result3)
# print(result4)
# print(result5)

# # 9. Check Vowel or Consonant
# def vowelOrConsonant(ch):
#     if ch.isalpha() and ch in "aeiouAEIOU":
#         return ch, "it is a vowel"
#     elif ch.isalpha():
#         return ch, "it is a consonant"
#     else:
#         return ch,"invalid character"
# result1=vowelOrConsonant('a')
# result2=vowelOrConsonant('B')
# result3=vowelOrConsonant('E')
# result4=vowelOrConsonant('7')
# result5=vowelOrConsonant('@')
# print(result1)
# print(result2)
# print(result3)
# print(result4)
# print(result5)

# # 10. Simple Calculator
# def calculator(a, b, operator):
#     if operator=="+":
#         return a+b,"add"
#     elif operator=="-":
#         return a-b,"sub"
#     elif operator=="*":
#         return a*b,"multi"
#     elif operator=="/":
#         return a/b,"div"
#     else:
#         return operator,"invalid"
# result1 = calculator(10, 5, '+')
# result2 = calculator(10, 5, '-')
# result3 = calculator(10, 5, '*')
# result4 = calculator(10, 5, '/')
# result5 = calculator(10, 5, '%')
# print(result1)
# print(result2)
# print(result3)
# print(result4)
# print(result5)

# # 11. Print Numbers from 1 to N
# def printNumbers(n):
#     for i in range(1,n+1):
#         print(i)
# printNumbers(5)
# printNumbers(10)

# # 12. Print Even Numbers
# def printEvenNumbers(n):
#     for i in range(1,n+1):
#         if i%2==0:
#             print(i)
# printEvenNumbers(10)
# printEvenNumbers(20)

# # 13. Print Odd Numbers from 1 to N
# def printOddNumbers(n):
#     for i in range(1,n+1):
#         if i%2==1:
#         #if i%2!=0:
#             print(i)
# printOddNumbers(10)
# printOddNumbers(20)

# # 14. Find the Sum of Numbers from 1 to N
# def sumOfNumbers(n):
#     total=0
#     for i in range(1,n+1):
#         total=total+i
#     return total
# result1 = sumOfNumbers(5)
# result2 = sumOfNumbers(10)
# print(result1)
# print(result2)

# # 15. Find the Factorial of a Number
# def factorial(n):
#     total=1
#     for i in range(1,n+1):
#         total=total*i
#     return total
# result1 = factorial(5)
# result2 = factorial(4)
# result3 = factorial(3)
# print(result1)
# print(result2)
# print(result3)

# # 16. Count the Number of Digits in a Number
# def countDigits(n):
#     count = 0
#     while n>0:
#         n=n//10
#         count = count + 1
#     return count
# result1 = countDigits(12345)
# result2 = countDigits(789)
# result3 = countDigits(5)
# result4 = countDigits(123456789)
# print(result1)
# print(result2)
# print(result3)
# print(result4)

# # 17. Reverse a Number
# def reverseNumber(n):
#     reverse=0
#     while n>0:
#         digit = n % 10
#         reverse = reverse * 10 + digit
#         n = n // 10
#     return reverse
# result1 = reverseNumber(12345)
# result2 = reverseNumber(789)
# result3 = reverseNumber(123)
# result4 = reverseNumber(4567)
# print(result1)
# print(result2)
# print(result3)
# print(result4)

# # 18. Check Prime Number
# def primeOrNot(n):
#     if n<=1:
#         return n, "Not a Prime Number"
#     for i in range(2,n):
#         if n%i==0:
#             return n,"Not a Prime Number"
#     return n, "Prime Number"
# result1=primeOrNot(21)
# result2=primeOrNot(7)
# result3=primeOrNot(2)
# print(result1)
# print(result2)
# print(result3)

# # 19. Find Factors of a Number
# def findFactors(n):
#     for i in range(1,n+1):
#         if n%i==0:
#             print(i)
# result = findFactors(12)
# print(result)

# def findFactors(n):
#     factors = []
#     for i in range(1, n+1):
#         if n % i == 0:
#             factors.append(i)
#     return factors
# result=findFactors(12)
# print(result)

# # 20. Count Even and Odd Digits
# def countEvenOddDigits(n):
#     evenCount = 0
#     oddCount = 0
#     while n > 0:
#         digit = n % 10
#         if digit % 2 == 0:
#             evenCount = evenCount + 1
#         else:
#             oddCount = oddCount + 1
#         n = n // 10
#     return evenCount, oddCount
# result = countEvenOddDigits(123456)
# print(result)

# # 21. Find the Largest Digit
# def largestDigit(n):
#     largest = 0
#     while n > 0:
#         digit = n % 10
#         if digit>largest:
#             largest =digit
#         n = n//10
#     return largest
# result = largestDigit(12345678)
# print(result)

# # 22. Find the Smallest Digit
# def smallestDigit(n):
#     smallest = n
#     while n > 0:
#         digit = n % 10
#         if digit<smallest:
#             smallest =digit
#         n = n//10
#     return smallest
# result = smallestDigit(12345678)
# print(result)

# # 23. Check Perfect Number
# def perfectNumber(n):
#     total = 0
#     for i in range(1,n):
#         if n % i == 0:
#             total = total + i
#     if total==n:
#         return True
#     else:
#         return False
# print(perfectNumber(6))
# print(perfectNumber(28))
# print(perfectNumber(12))

# # 24. Fibonacci Series
# def fibonacciSeries(n):
#     a=0
#     b=1
#     for i in range(n):
#         print(a,end=" ")
#         c=a+b
#         a,b=b,c
# fibonacciSeries(5)
# fibonacciSeries(7)
# fibonacciSeries(10)

# # 25. Check Strong Number
# def strongNumber(n):
#     original = n
#     total = 0
#     while n > 0:
#         digit = n % 10
#         fact = 1
#         for i in range(1, digit + 1):
#             fact = fact * i
#         total = total + fact
#         n = n // 10
#     if total == original:
#         return True
#     else:
#         return False
# print(strongNumber(145))
# print(strongNumber(2))
# print(strongNumber(123))
# print(strongNumber(40585))

# # 26. Number Guessing Game
# def guessNumber(secret, guess):
#     if guess>secret:
#         return "too high"
#     elif secret>guess:
#         return "too low"
#     elif guess==secret:
#         return "correct"
# print(guessNumber(50, 60))
# print(guessNumber(50, 40))
# print(guessNumber(50, 50))

# # 27. Check Palindrome Number
# def palindromeNumber(n):
#     rev=0
#     original=n
#     while n>0:
#         digit = n % 10
#         rev = rev * 10 + digit
#         n = n // 10
#     if rev==original:
#         return True
#     else:
#         return False
# print(palindromeNumber(121))
# print(palindromeNumber(1331))
# print(palindromeNumber(123))
# print(palindromeNumber(454))  

# # 28. Check Armstrong Number
# def armstrongNumber(n):
#     original = n
#     count = 0
#     while n > 0:
#         count = count + 1
#         n = n // 10
#     n = original
#     total = 0
#     while n > 0:
#         digit = n % 10
#         total = total + digit ** count
#         n = n // 10
#     if total == original:
#         return True
#     else:
#         return False
# print(armstrongNumber(153))
# print(armstrongNumber(370))
# print(armstrongNumber(371))
# print(armstrongNumber(407))
# print(armstrongNumber(123))

# # 29. Sum of Digits
# def sumOfDigits(n):
#     total = 0
#     while n > 0:
#         digit = n % 10
#         total = total + digit
#         n = n // 10
#     return total
# print(sumOfDigits(1234))
# print(sumOfDigits(567))
# print(sumOfDigits(999))
# print(sumOfDigits(100))

# 30. Print Prime Numbers from 1 to N
def printPrimeNumbers(n):
    for num in range(2, n + 1):
        count = 0
        for i in range(1, num + 1):
            if num % i == 0:
                count = count + 1
        if count == 2:
            print(num, end=" ")
printPrimeNumbers(10)
printPrimeNumbers(20)