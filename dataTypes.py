#Data types-> 2types
#1. Primitive Data types or value Types
#2.Non-Primitive Data Types or Reference types

#1.Primitive Data Types or value Types

#1. int
num=2

#2. float -> A number with decimal point
n=2.5

#3. String -> sequence of characters enclosed in double quotation
name="sruthi"

#4. Boolean 
is_active=True # false

#2. Non-primitive Data Types or Refernce Types

#1. List -> series of elements separeated comas enclosed [].
#  it is mutable and we can modify the list.
nums=[10,20,30,40,50]
print(nums)
#length -> number of elements
n=len(nums)
li=n-1
print(n)
print(0, " to ",li)
print(nums[2])

nums.append(60)
print(len(nums))
nums.pop() #removing last element
print(nums)
nums.remove(30)
print(nums)

#2.Tuple ->() series of elements enclosed in () parentheses
#  it is immutable we cant change.
numbers=(10,20,30,40,50,60)
print(numbers[4])

#3. set -> {} ->which doesnt allow the duplicates, but mutable
#  it only access the mutable values.
temp={10,20,30,40,50,10,20,30}
temp.add(60)
temp.add(40)
print(temp)

#4. Dictionary -> data is stored in key value pair
students={
    "id":101,
    "name":"sruthi",
    "course":"Python",
    "marks":25,
    "age":23
}
print(students["id"])
print(students["name"])
print(students["course"])
print(students.keys())