#output
print("Hello world","siya")

#variables
name = "siya"
age = 20

print(name, age)
print(type(name))

#input

name = input("Enter your name :")
print(name)
print("hello", name)
print("hello" + name)
print("hello " + name)
print("hello" + " " + name)

#Type Casting -> explicit

age = input("Enter your age :")
new_age = int(age) + 1
print(new_age)
print(2 + int(1.99))

#Type Conversion -> implicit

print(1+2.5)

#String ops

name = "Siya Agrawal"
print(name.upper())
print(name.lower())
print(name) #immutable -> strings do not change

#find
print(name.find("gra")) #return index pos

#replace
print(name.replace("Agrawal", "hehe"))

#check for presence
print("S" in name)

#arithmetic operators

print(1+2)
print(1-2)
print(1*2)
print(5/3)
print(5//3)
print(5%3) 
print(5**3) #power

#operator precedence
#() > /,* > +,-

print((2+5) * 3)

#comparison operators
# <, >, <=, >=, ==, !=

print(2!=2)

#logical operators -> OR,AND,NOT

st1 = 2>5
st2 = 2>3

print(st1 or st2)
print(st1 and st2)
print(not st1)

#conditional statements

age = 17

#indentation

if(age >= 18):
    print("nice")
    print("woo")
elif age<18:
    print("boo")

print("end")

#range

# nums = range(5)

# print(nums)

# #1 to 5
# range(1, 6)

# range(start = 0, stop, step = 1)

#while loop

i = 1
while(i<=5):
    print(i)
    i = i+1
print("end")

#for loops

#0 to 4
for i in range(5):
    print(i)

#1 to 5
for i in range(1,6):
    print(i)

for i in range(1,11):
    if(i%2==0):
        print(i)

for i in range(2,11,2):
    print(i)

#break and continue

for i in range(1,51):
    if(i==21):
        break
    if(i%3==0):
        print(i)

print("end")

#list - Mutable

marks = [90,89,90,91,92, 'A' , 34.5]
print(marks, type(marks))

#list operation
#1. length

print(len(marks))

#2. index

print(marks[0])
print(marks[-1])

#3. slicing a list -> list[st:end]

print(marks[0:4])
print(marks[-3:-1])
print(marks[:])
print(marks[0:])
print(marks[:5])


for score in marks:
    print(score)

#append

marks.append(50)
print(marks)

#insert

marks.insert(1,41)
print(marks)

print(50 in marks)

marks.clear()
print(marks)

#Tuple - Immutable

marks = [89,54,89,43,90]

#1. length

print(len(marks))

#2. index

print(marks[0])
print(marks[-1])

#3. slicing a list -> list[st:end]

print(marks[0:4])
print(marks[-3:-1])
print(marks[:])
print(marks[0:])
print(marks[:5])


for score in marks:
    print(score)

#occurence

print(marks.count(89))
print(marks.index(54))

#set -> unique items collection

marks = {45,67,8,9,54,45}
print(len(marks),marks)

for score in marks:
    print(score)

#dictionary {key=>value} -> mutable

marks = {"Maths" : 99, "sci" : 89, "phy" : 70, "chem" : 89}
print(marks, type(marks))

print(marks["phy"])
marks["chem"] = 90
marks["english"] = 94
print(marks["chem"],marks["english"])

for key in marks:
    print(key, marks[key])


#function define

def calc_gst(price):
    new_price = price + (price*1.8)
    print(new_price)

calc_gst(100) #function call


#module functions

from math import sqrt,log2

print(sqrt(16))
print(log2(16))

import random
print(random.random()) #0 to 1
print(random.randint(1,10))