"""

class student:
    def __init__(self):
        self.rollno=None
        self.name=None
obj=student()


class Student:
    clgname="MIET"
    def __init__(self,sid,name,branch,sem,cgpa,email):
        self.sid=sid
        self.name=name
        self.branch=branch
        self.sem=sem
        self.cgpa=cgpa
        self.email=email

    def printdetails(self):
        print(f"
Sid:  {self.sid}
Name:  {self.name}
Branch: {self.branch}
Semester: {self.sem}
CGPA:     {self.cgpa}
college name: {Student.clgname}")
        
s1=Student(101,"James","CSE",8,9,"James@gmail.com")
s2=Student(102,"Rames","BSE",3,4,"Rames@gmail.com")
s1.printdetails()
s2.printdetails()

"""

class Employee:
    def __init__(self,eid,name,sal):
        self.eid=eid
        self.name=name
        self.sal=sal
    def displaydetails(self):
        print(f'''
Sid:   {self.eid}
Name:  {self.name}
Salary {self.sal}''')

s1=Employee(101,"james",1000)
s2=Employee(102,"rames",2000)
s1.displaydetails()
s2.displaydetails()