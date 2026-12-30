# A Python program to define Student class and create an object to it.
# Also call the method and display the student's details.

class Student:
    def __init__(self):             # This is a special method called constructor
        self.name = 'Jay'
        self.age = 20
        self.marks = 95

    def talk(self):                 # This is an instance method
        print('Hi I am ', self.name)
        print('My age is', self.age)
        print('My marks are', self.marks)
    

s1 = Student()  # create an instance to Student class
s1.talk()       # call the method using the instance. 


"""
Program Notes:



"""