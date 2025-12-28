class student:
    grade=10
    print("The grade is ",grade)

std=student()
print(std.grade)

class student1:
    grade1=12
    name="John"
    def introdction(self):
        print("My name is ",self.name)
    def gradeinfo(self):
        print("My grade is ",self.grade1)
    def details(self):
        print("My name is ",self.name," and my grade is ",self.grade1)

std1=student1()
std1.introdction()
std1.gradeinfo()
std1.details()

class parrot:
    species="Bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def sing(self,song):
        return "{} sings {}".format(self.name,song)
    def dance(self):
        return "{} is now dancing".format(self.name)
blu=parrot("Blu",10)
print(blu.sing("Happy"))
print(blu.dance())
