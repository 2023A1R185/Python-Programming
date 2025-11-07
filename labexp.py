"""
#Activity -1:- To demonstrates type checking of various data types and the 
# use of the following built-in functions:

#abs(),len(),min(),round(),isalnum(),type()


# Define variables of different data types
integer_num = -25
float_num = 7.895
string_text = "Hello123"
list_data = [10, 20, 30, 5, 15]
mixed_string = "Welcome!"
alphanumeric_string = "Test123"

# 1. type(): Returns the type of a variable.
#Examples:
print("1. type() function:")
print("Type of integer_num:", type(integer_num))       
print("Type of float_num:", type(float_num))           
print("Type of string_text:", type(string_text))       
print("Type of list_data:", type(list_data))       
print()

# 2. abs(): Returns the absolute (non-negative) value of a number.
#Examples
print("2. abs() function:")
print("Absolute value of", integer_num, "is", abs(integer_num))  
print()

# 3. len(): Returns the number of items in an object (string, list, etc.)
#Examples
print("3. len() function:")
print("Length of string_text is", len(string_text))     
print("Length of list_data is", len(list_data))         
print()

# 4. min(): Returns the smallest item in an iterable or between arguments.
#Examples
print("4. min() function:")
print("Minimum in list_data is", min(list_data))        
print()

# 5. round(): Rounds a number to the nearest integer or specified decimal places.
#Examples
print("5. round() function:")
print("Rounded value of", float_num, "is", round(float_num))      
print("Rounded value to 2 decimals:", round(float_num, 2))         
print()

# 6. isalnum(): Returns True if all characters in the string are alphanumeric (letters or digits).
#Examples
print("6. isalnum() function:")
print("Is string_text alphanumeric?", string_text.isalnum())       
print("Is mixed_string alphanumeric?", mixed_string.isalnum())     
print("Is alphanumeric_string alphanumeric?", alphanumeric_string.isalnum())


#Activity-8:-Python program that converts temperature to and from Celsius and Fahrenheit. The user can choose the direction of conversion. 


print("Temperature Conversion Program")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit =  (celsius * 9/5) + 32
    print(str(celsius)," C is equal to ",str(fahrenheit)," F")

elif choice == 2:
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(str(fahrenheit)," F is equal to ",str(celsius),"°C")

else:
    print("Invalid choice. Please enter 1 or 2.")

    

#Activity3:- Performing string slicing and basic operation on string object

st="Welcome to Python world"

#counting number of alphabets
import string
allalpha= string.ascii_letters
count=0
for char in st:
  if char in allalpha:
    count+=1

print(f"no of alphabets in string ={count}")


#extract character in a given range
startindex=int(input("enter start index"))
endindex=int(input("enter end index"))   #end index will be exclusive
newstr=st[startindex:endindex]
print(newstr)


#checking whether string is alpha numeric or not
if st.isalnum():
  print("String is alphanumeric")
else:
  print("String is not alphanumeric")


#Ex4:write a program to perform searching operation using linear and binary search.

# ==========================
#  BINARY SEARCH SECTION
# ==========================

print("\n--- Binary Search ---")
n = int(input("Enter the limit for binary search: "))  # taking limit
arr = list(map(int, input(f"Enter {n} numbers separated by space: ").split()))

arr.sort()  # Binary search requires sorted list
print("Sorted list for binary search:", arr)

num = int(input("Enter the number you want to search using binary search: "))
minidx = 0
maxidx = len(arr) - 1

while minidx <= maxidx:
    mididx = (minidx + maxidx) // 2
    if num == arr[mididx]:
        print(f" Number found at index {mididx} using binary search.")
        break
    elif num > arr[mididx]:
        minidx = mididx + 1
    else:
        maxidx = mididx - 1
else:
    print(" Number is not in the list (binary search).")

# ==========================
#  LINEAR SEARCH SECTION
# ==========================

print("\n--- Linear Search ---")
n = int(input("Enter the limit for linear search: "))  # taking limit
arr = list(map(int, input(f"Enter {n} numbers separated by space: ").split()))

print("List for linear search:", arr)
num = int(input("Enter the number you want to search using linear search: "))

found = False
for idx in range(len(arr)):
    if arr[idx] == num:
        print(f" Number found at index {idx} using linear search.")
        found = True
        break

if not found:
    print(" Number is not in the list (linear search).")


#Ex5: wap to reverse every kth row in a matrix

# Step 1: Input number of rows
row = int(input("Enter the number of rows: "))

# Step 2: Input matrix rows
mat = []
for i in range(row):
    r = list(map(int, input(f"Enter elements of row {i+1} separated by space: ").split()))
    mat.append(r)

# Step 3: Display original matrix
print("\nOriginal Matrix:")
for i in mat:
    print(i)

# Step 4: Input k (row interval to reverse)
k = int(input("\nEnter the interval k (e.g., every k-th row to reverse): "))

# Step 5: Reverse every k-th row (1-based indexing)
for i in range(k - 1, len(mat), k):
    mat[i] = mat[i][::-1]

# Step 6: Display modified matrix
print("\nModified Matrix:")
for i in mat:
    print(i)


#EX10:
# WAP to create a simple calculator using switch case and function for every operation.
n = int(input("Enter first number: "))
m = int(input("Enter second number: "))
op = input("Enter the operation (+,-,*,/,//,%,**) : ")

match op:
    case "+":
        print("Result:", n + m)
    case "-":
        print("Result:", n - m)
    case "*":
        print("Result:", n * m)
    case "/":
        print("Result:", n / m)
    case "//":
        print("Result:", n // m)
    case "%":
        print("Result:", n % m)
    case "**":
        print("Result:", n ** m)
    case _:
        print("Invalid operation")
        
#Ex11:

# import math
import math

# Inputs: lengths of the sides
a = float(input("Enter length of side a: "))
b = float(input("Enter length of side b: "))
c = float(input("Enter length of side c: "))

# Sort sides so that largest is last (potential hypotenuse)
sides = sorted([a, b, c])
a, b, c = sides[0], sides[1], sides[2]

# Check for right-angled triangle using Pythagorean theorem
if round(a**2 + b**2, 5) == round(c**2, 5):
    print("The triangle is a right-angled triangle.")
else:
    print("The triangle is not a right-angled triangle.")

# Calculate area using Heron's formula
S = (a + b + c) / 2
area = math.sqrt(S * (S - a) * (S - b) * (S - c))
print(f"The area of the triangle is: {area:.2f}")


#EX:create list of student record and search a student record using dictionary
students=[]
def add_student(roll_no,name,grade):
    student={"roll_no":roll_no,"name":name,"grade":grade}
    students.append(student)
def search_student(roll_no):
    for student in students:
        if student["roll_no"]==roll_no:
            return student
    return None
add_student(101,"Alice","A")
add_student(102,"Bob","B")
add_student(103,"charlie","A+")
search_roll=int(input("enter roll no to search: "))
result=search_student(search_roll)
if result:
    print("student found: ")
    print(f"roll no:{result['roll_no']}")
    print(f"Name:{result['name']}")
    print(f"Grade:{result['grade']}")
else:
    print("Student not found")



# 31-10-25

#EX2:wap to illustrate iteration over list and dictionary
lst=["c","cpp","js","php","python"]
print(lst)
print("\nitems of list:-")
for i in lst:
    print(i)

d={"R":"Red","G":"Green","B":"Blue","C":"Cyan"}
print(d)

print("keys of dictionary:-")
for key in d.keys():
    print(key,end=" ")

print("\n\nvalues of dictionary:-")
for value in d.values():
    print(value,end=" ")

print("\n\nitems of dictionary:-")
for item in d.items():
    print(item,end=" ")

"""
#EX7:database using list and tuples

database=[]
def createdatabase():
    count=int(input("enter the number of students"))
    for i in range(count):
        sid=int(input("enter student id"))
        name=input("enter student name")
        branch=input("enter branch name")
        sem=int(input("enter semester"))
        email=input("enter student's email")

        record=(sid,name,branch,sem,email)
        database.append(record)

def printrecords():
    print("Student database".center(60,"-"))
    print(f"{'Sid':<10}{'Name':<15}{'Branch':<10}{'Sem':<5}{'Email':<20}")
    print("".center(60,"-"))
    for record in database:  
        print(f"{record[0]:<10}{record[1]:<15}{record[2]:<10}{record[3]:<5}{record[4]:<20}")
    print("".center(60,"-"))

createdatabase()
printrecords()



"""
#Ex12:
#create  a function max_of_three that takes 3 numbers as arguments and returns the largest of them and also
#create a parameter function that checks whether a given number is armstrong or not

def max_of_three(num1,num2,num3):
    if num1>num2:
        if num1>num3:
            return num1
        else:
            return num3
    else:
        if num2>num3:
            return num2
        else:
            return num3
        
num1,num2,num3=map(int,input("enter three numbers seperated by space").split(' '))
res=max_of_three(num1,num2,num3)
print(res,"is greater of all")

"""

