print(5/2)
import math
a=math.sqrt(25)

print(5/2)
print(a)
print(math.floor(4.1))
print (type([]), type(()), type({}), type(list([])), type(5), type(5.0), type("5"))
# print all the mutable and immutable data types in python
print("Mutable data types: list, dict, set")
print("Immutable data types: int, float, tuple, str")
print("Type conversion in python")
print(int(5.0)) # float to int
print(float(5)) # int to float      
print(str(5)) # int to str
print(list((1,2,3))) # tuple to list
# show diffrent type of operators in python

print("Arithmetic operators: +, -, *, /, %, **, //")
print("Comparison operators: ==, !=, >, <, >=, <=")
print("Logical operators: and, or, not")
print("Assignment operators: =, +=, -=, *=, /=, %=, **=, //=")
print("Bitwise operators: &, |, ^, ~, <<, >>")
print("Membership operators: in, not in")
print("Identity operators: is, is not") 
print("Operator precedence in python")

print(len((1,)))

# show logical operators in different data types

print(True and False)
print(True or False)
print(not True)
print([] and [1,2,3])   
print(501 and 100)
print("" or "Hello")
print(0 or 42)

print(None or "Python")
print(None and "Python")
print(0 and "Python")   
print(42 and "Python")
print("" and "Python")      

print("Hello" and "Python")
print("Hello" or "Python")  
print([1,2,3] and [4,5,6]) 
print([1,2,3] or [4,5,6])  

from copy import copy, deepcopy
a = [1, 2, [3, 4]]
b = copy(a)
c = deepcopy(a)

a[2][0] = 'Changed'
a[1] = 'Modified'

print(a)  # Output: [1, 2, ['Changed', 4]]
print(b)  # Output: [1, 2, ['Changed', 4]]
print(c)  # Output: [1, 2, [3, 4]]
b[1] = 'Altered'
b[2][1] = 'Updated'
print(a)  # Output: [1, 2, ['Changed', 'Updated']]
print(b)  # Output: [1, 'Altered', ['Changed', 'Updated

# shallow copy me normal val ka copy create ho jata hai, but nested val ka reference copy hota hai
# deep copy me normal aur nested dono ka copy create hota hai

# reference ko modify karenge to original bhi change hoga

# what happenes when we use = operator
x = [1, 2, 3]
y = x  # y references the same list as x
y[0] = 'Changed'
print(x)  # Output: ['Changed', 2, 3]

# when we pass a list to a function then it is passed by reference
def modify_list(lst):
    lst[0] = 'Modified'

my_list = [1, 2, 3]
modify_list(my_list)
print(my_list)  # Output: ['Modified', 2, 3]

# how to pass by value
def modify_list_val(lst):
    lst = lst.copy()  # Create a shallow copy of the list
    lst[0] = 'Modified'

# a = input("Enter a number: " )

# print(a+ "234", type(a))
print(5**3)
print(pow(5,3))

print(type(None))


print(id(a))

with open("sample.txt", "w") as f:
    f.write("Hello, World!")
    f.write("\nThis is a sample file.")

f1 = open("sample.txt", "r")   
content = f1.read()
print(content)
f1.close()




# # how to delete a file in python
# import os
# os.remove("sample.txt")
# # os.rmdir("sample_dir")  # remove empty directory
# # os.mkdir("dir12")

# # os.makedirs("dir1/dir2/dir3")  # create nested directories
# os.rmdir("dir12")  # remove empty directory
# import shutil
# shutil.rmtree("dir1")  # remove non-empty directory



class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):   # Inherits Animal
    def speak(self):
        print("Bark")


class Cat(Animal):   # Inherits Animal
    def __init__(self):
        self.name = "Cat"
        self.__age = 5  # Private attribute
    def walk(self):
        print("Cat walks" ,self.__age)

a = Animal()
a.speak()  # Output: Animal sound

c = Cat()
c.speak()  # Output: Animal sound

import time

import collections
print(int(time.time()))

# import stack in python
stack = collections.deque()
stack.append(1)
stack.append(2)
stack.append(3)
print(stack)  # Output: deque([1, 2, 3])
a=stack.pop()
print(a)  # Output: 3
print(stack)  # Output: deque([1, 2])
b= stack.popleft()
print(b)  # Output: 1
print(stack)  # Output: deque([2])


# python me stack aur queue dono ke liye deque use hota hai

from time import sleep
for i in range(5):
    print(i)
    sleep(5)
print("Done")