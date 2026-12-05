# a,b,c = 1,2,"test"
# print(f'were testing something {a}, {b}, and {c}')
#
# #List: uses []
# test = [1,2,"test", 9]
#
# print(test) #printing the whole list
# test.insert(3, "new") #another way of adding a value to the list, but you can pick where you want to add it
# print(test)
#
# test.append("Bird") #add item at the end of the list
# print(test)
#
# del test[0] # remove item from the list
# print(test)

#Tuple: uses () - are immutable which means you cannot change them

#Dictionary: uses {} - are mutable which means you can change them

# stu = {"First name": "John", "Last name": "Doe", "Grade": 9, "Class": "Algebra"}
# # print(stu)
# # print(stu["First name"],stu["Grade"])

# #Simple way to write
# stu = {}
# stu["FirstName"] = "John"
# stu["LastName"] = "Doe"
# stu["Grade"] = 9
# stu["Class"] = "Algebra"
# print(stu)


# #Control Statement
# name = input("Enter your name: ")
# if name == "Jose":
#     print(f"Hello, {name}! How is your day going so far?")
# else:
#     print(f'Have a great day {name}!')
#

# #For Loops
# for i in range(5+1):
#     if i % 2 == 0:
#         print(i, "even")
#     else:
#         print(i, "odd")

#Memorie Refresh 11.30.26
#printing hello world!
print("hello world!")

#printing a list []
# a = [1,-6,"a",2.5]
# print(a)
# print(a[0])
# print(a[::2])
# print(a[::-2])
# print(a[::3])

# changing something from the list
# a = [1,-6,"a",2.5]
# b= [-33, 12,.19]
# a.append(33)
# print(a)
# # to remove something from the list
# a.remove(33)
# print(a)
# print(a+b)

# #Tuple () - data/numbers that cannot be CHANGE
# a = (5.9, 33, 'College')
# height, age, occupation = a
# print(f'Johny is {age} years old,currently in {occupation} with a {height} height.')

#dictionary- great for structuring data {}
# students = {
#     "name": "jack",
#     "age": 29,
#     "status": True
# }
# # print(students)
# # print(students["name"])
# # print(students["age"])
# # print(students["status"])
# #updating jack's status to innactive
# students["status"] = False
# students["email"] = "jack.testing@yahoo.com"
# print(students)
# print(students["name"])
# print(students["age"])
# print(students["status"])
#
# if "email" in students:
#     print(students["email"])

# set- they are like list but they don't print out duplicates(if they are written the same way) {}
# fruits = {"Apple", "orange", "pair", "orange", "apple"}
# print(fruits)
#
# if "pair" in fruits:
#     print('true')
# else:
#     print('false')

#12/1/26
#Write a script that prints every other number from 1 to 20, starting with 1.

# for i in range(1,20):
#     if i % 2 != 0:
#         print(i)

# #Loop through the list and create a new list called evens that only contains the even numbers.
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
# nums2 = []
# for i in nums:
#     if i % 2 == 0:
#         nums2.append(i)
# print(nums2)

"""
Exercise 3: The "Sum" Function 🧮
Goal: Practice def, loops, and variables.

Write a function called sum_of_odds(numbers) that:

Takes a list of numbers as an argument.
Uses a loop to find all the odd numbers.
Returns the total sum of those odd numbers.
"""


def sum_of_odds(numb):
    sum = 0
    for i in numb:
        if i % 2 != 0:
            sum =  sum + i
    #return sum
    print(f'The sum is: {sum}')

numb =[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = sum_of_odds(numb)