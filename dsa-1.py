class Student:
    def __init__(self, rollno, name, course):
        self.rollno = rollno
        self.name = name
        self.course = course

    def display(self):
        print("My roll number is " + str(self.rollno))
        print("My name is " + self.name)
        print("My course is " + self.course)

s1 = Student(101, "John", "CSE")
s1.display()

s2 = Student(102, "Raj", "CSBS")
s2.display()
