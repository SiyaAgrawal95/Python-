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
