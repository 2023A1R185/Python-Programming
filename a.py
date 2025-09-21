"""
#important:
#everything is object in terms of python
num1=10
num2=4
print("sum=",num1+num2)
print("sub=",num1-num2)
print("div=",num1/num2)
print("mult=",num1*num2)
print("floor div=",num1//num2)
print("remainder=",num1%num2)
print("exponent=",num1**num2)

a=int(input("enter 1st no"))
b=int(input("enter 2nd no"))
c=a+b
print("sum of 2no is",c)

# FLOW CONTROL
a=int(input("enter 1st no"))
b=int(input("enter 2nd no"))
if(a%2==0 and b%2==0):
    c=a+b
    print("sum of 2no is",c)
else:
    print("no output")

c=int(input("enter your percentage"))
if(100>=c>=90):     # means-> if c<=100 and c>=90
    print("A")
elif(90>c>=80):
    print("B")
elif(80>=c>=70):
    print("C")
else:
    print("No Grade")

c=int(input("enter any no"))
if(c>0):
    print("no is positive")
elif(c<0):
    print("no is negative")
else:
    print("no is zero")

d=int(input("enter percentage"))
if(d>=60):
    print("first div")
    if(d>=75):
        print("with distinction")
else:
    print("pass")

c=int(input("enter 1st no"))
d=int(input("enter 2nd no"))
e=int(input("enter 3rd no"))

if c>d:
    if c>e:
        print(c)
    else:
        print(e)
else:
    if d>e:
        print(d)
    else:
        print(e)


print(max(c,d,e))

#SWITCH STATEMENT
a=int(input("enter no. of rows between (1-7)"))
match a:
    case 1:print("sunday")
    case 2:print("monday")
    case 3:print("saturday")
    case _:print("invalid choice")

char = input("enter a character")
if len(char)==1:
    match char:
        case 'a':print("vowel")
        case 'e':print("vowel")
        case 'i':print("vowel")
        case 'o':print("vowel")
        case 'u':print("vowel")
        case _:print("consonant")
else:
    print("inavalid character")

#ITERATIVE STATEMENTS:for,while
r=0
while(r<5):
    print("hello")
    r+=1

while True:
    print("hello")
    choice=input("do you want to print it again y/n")
    if choice=='n':
        break

import random
num=random.randint(1,100)
count=0
name=input("enter your name")
while True:
    count+=1
    guess=int(input("guess the number"))
    if(guess<num):
        print("number too low")
    elif guess>num:
        print("number too high")
    else:
        break
print("cong",name,"you have guessed the number in",count)


for a in range(1,6):
    for b in range(a):
        print("*",end=" ")
    print()


# LOOPS ASSIGNMENTS
#1) print all natural no.s from 1 to n using while loops
num=1
limit=int(input("enter any no"))
while(num<=limit):
    print(num)
    num+=1


#3)print even no.s between 1 to 100 using while loop 

a=2
while(a<=100):
    print(a)
    a+=2


#4)print sum of all natural no.s between 1 to n using for loop
a=1
s=0
b=int(input("enter any no"))
for a in range(1,b+1):
    print(a)
    s+=a
print("Sum of all natural no.s=",s)


#5)print sum of all even no.s between 1 to n 
a=2
s=0
b=int(input("enter any no"))
for a in range(a,b+2,2):
    print(a)
    s+=a
print("Sum of all even no.s=",s)


a=2
b=1
while(b<=10):
    print(a,"x",b,"=",a*b)
    b+=1


#2)print all natural no.s in reverse order
a=50
while(a>=1):
    a-=1
    print(a)


for a in range(1,6):
    for b in range(a):
        print(a,end=" ")
    print()

for a in range(1,6):
    for b in range(a):
        print(b,end=" ")
    print()

for a in range(1,6):
    for b in range(a):
        print(b," ",end=" ")
    print()

c=1
for a in range(1,6):
    for b in range(a):
        print(c," ",end=" ")
        c+=1
    print()



c=1
for i in range(1,6):
    for j in range(i):
        print(chr(c+64)," ",end=" ")
        c+=1
    print()


for i in range(1,6):
    for j in range(i):
        print(chr(j+65)," ",end=" ")
    print()
"""