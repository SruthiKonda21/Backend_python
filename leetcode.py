# # 3110. Score of a String
# s="hello"
# ans=0
# for i in range(len(s)-1):
#     #print(s[i])
#     ch1=ord(s[i])
#     ch2=ord(s[i+1])
#     ans=ans+abs(ch1-ch2)
# print(ans)
# #return ans
# #print(ord('a'))

# # 2011. Final Value of Variable After Performing Operations
# #operations = ["--x","x++","x++"]
# #operations=["++x","++x","x++"]
# operations=["x++","++x","--x","x--"]
# x=0
# for i in range(len(operations)):
#     #print(operations[i])
#     if operations[i]=="++x" or operations[i]=="x++":
#         x=x+1
#     else:
#         x=x-1
# print(x)
# #return x

# # for each loop
# nums=[10,20,30,40,50,60]
# # for i in range(len(nums)):
# #     print(nums[i])
# for num in nums:
#     print(num)

# #operations
# operations=["x++","++x","--x","x--"]
# x=0
# for a in operations:
#     if a=="++x" or a=="x++":
#         x=x+1
#     else:
#         x=x-1
# print(x)

# # 1108. Defanging an IP Address
# #address = "1.1.1.1"
# address = "255.100.50.0"
# ans=""
# for ch in address:
#     if ch==".":
#         ans=ans+"[.]"
#     else:
#         ans=ans+ch
# print(ans)

# # 771. Jewels and Stones
# jewels = "aA"
# stones = "aAAbbbb"
# jewels = "z"
# stones = "ZZ"
# ans=0
# for i in range(len(stones)):
#     for j in range(len(jewels)):
#         if stones[i]==jewels[j]:
#             ans=ans+1
#             break
# print(ans)

###################################################

# # 1. two sum
# nums = [2,7,11,15]
# target = 9
# nums = [3,2,4]
# target = 6
# nums = [3,3]
# target = 6
# def twoSum():
#     for i in range(len(nums)):
#         for j in range(i+1,len(nums)):
#             if j>i:
#                 if nums[i]+nums[j]==target:
#                     return i,j
# result = twoSum()
# print(result)

# # 2. valid anagram
# s = "anagram"
# t = "nagaram"
# s = "rat"
# t = "car"
# def isAnagram():
#     if len(s) != len(t):
#         return False
#     for i in range(len(s)):
#         count_s = 0
#         count_t = 0
#         for k in range(len(s)):
#             if s[k] == s[i]:
#                 count_s = count_s + 1
#         for j in range(len(t)):
#             if s[i] == t[j]:
#                 count_t = count_t + 1
#         if count_s != count_t:
#             return False
#     return True
# result = isAnagram()
# print(result)

# # 387. First Unique Character in a String
# #s = "leetcode"
# #s = "loveleetcode"
# s = "aabb"
# def firstUniqChar():
#     for i in range(len(s)):
#         count = 0
#         for j in range(len(s)):
#             if s[i] == s[j]:
#                 count = count + 1
#         if count == 1:
#             return i
#     return -1
# result= firstUniqChar()
# print(result)
                
# # 268. Missing Number
# #nums = [3, 0, 1]
# #nums = [0, 1]
# nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
# def missingNumber():
#     for i in range(len(nums)+1):
#         count=0
#         for j in range(len(nums)):
#             if i == nums[j]:
#                 count = count + 1
#         if count==0:
#             return i
# result=missingNumber()
# print(result)

# 189. Rotate Array
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3

#####################################################