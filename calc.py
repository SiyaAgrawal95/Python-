a = int(input("enter a: "))
b = int(input("enter b: "))
operator = input("enter function: ")

sum = a+b
diff = a-b
product = a*b
modulo = a%b
divide = a/b

if(operator=='sum'):
    print(sum)
elif(operator=='diff'):
    print(diff)
elif(operator=='product'):
    print(product)
elif(operator=='modulo'):
    print(modulo)
elif(operator=='divide'):
    print(divide)

print("end")
