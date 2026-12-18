def check(val):
    if(val%2==0):
        print("even")
    else:
        print("odd")

check(46)


def vowel(text):
    count = 0
    for character in text.lower():
        if character in 'aeiou':
            count += 1
    print(count)
vowel("siya")

def prime(val):
    for i in range(2, val):
        if(val%i==0):
            print("not")
            return
        
    print("yes")

prime(45)
