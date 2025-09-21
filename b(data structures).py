#creating string in python(5 different ways to create)
# 'james'
# '''james'''
# "james"
# """james"""
# str(123)

"""
#print("'james'")
st="hello"   " " 
for i in st:
    print(i,id(i))

a="hello"
a="world"
print(str(a))


a="hello"
print(a+"world")
print(a)


a="PYTHON"
for i in a:                             #IMPORTANT PART
    print(i,end=" ")
print(end=" ""\n")
print(a[0:3])    # P Y T
#print(a[3],a[3])


a=input("enter a string")
if(a==a[::-1]):
    print("Palindrome")
else:
    print("not palindrome")

st="abracadabra"
s=st[0]
for i in st[1:]:
    if i==st[0]:
        s+='$'
    else:
        s+=i
print(s)


st="welcome"
s=st[-2:]+st[2:-2]+st[:2]
print(s)


st="RAM"
for i in st:
    print(chr(ord(i)+32),end=" ")


#STRING FUNCTIONS

name="ritik"
age=45
a="my name is {} and my age is {}".format(name,age)         #STRING FORMAT
print(a)


arr=["eid","name","salary","email"]
emp=[101,"james","james@gmail.com",20]
print("{:<5}--{:<11}--{:>20}--{:>5}".format(*arr))
print("-"*50)                                                   #TABULAR FORMAT
print("{:<5}--{:<11}--{:>20}--{:>5}".format(*emp))


st="python"
st.encode(encoding="ascii",errors="strict")
print(st)


st="mississippi"
print(st.index("iss"))
name="Mr James Bond"
print(name.lstrip("Mr "))      #strip function removes only left and right most character
#replace


st="Python is an oop programming language"
st1="aeiou"
st2=("12345")
ttab=str.maketrans(st1,st2)
print(ttab)
print(st.translate(ttab))


import string
st="Python is an oop programming language"
st1=string.ascii_lowercase
st2=st1[::-1]
ttab=str.maketrans(st1,st2)
sstr=st.translate(ttab)
print(sstr)



st="james,king,blake,daku"   #split:converts string into array
arr=st.split(",")
print(arr)      
                               #conversion of array into string
st2=",".join(arr)
print(st2)



#identifier->rule is that it does not starts from digit

num=input("enter your contact number")
if num.isdigit() and len(num)==10:
    print("valid number")
else:
    print("invalid number")



st="hello"  
print(st.center(40))
print(st.ljust(40))
print(st.rjust(40))

#STAR PATTERNS

for i in range(1,6):
    print("*"*i)
    

for i in range(1,6):
    print("  "*(6-i),"* "*(2*i-1))
for i in range(4,0,-1):
    print("  "*(6-i),"* "*(2*i-1))



for i in range(4,0,-1):
    print("  "*(6-i),"* "*(2*i-1))
for i in range(1,6):
    print("  "*(6-i),"* "*(2*i-1))

"""
st="abracadabra"
print("a",st.replace("a","$"))
