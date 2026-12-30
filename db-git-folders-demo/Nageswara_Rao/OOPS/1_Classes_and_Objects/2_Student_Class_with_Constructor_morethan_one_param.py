class Student:

    def __init__(self, name='', age=0, marks=0):        # Constructor
        self.name = name
        self.age = age
        self.marks = marks

    
    def talk(self):                         # instance method
        print('Hi I am ', self.name)
        print('My age is', self.age)
        print('My marks are', self.marks)



s1 = Student()          # Constructor called without any arguments
s1.talk()
print('----------------------------------')

s1 = Student('Chandra', 36, 100) # Constructor called with 2 arguments
s1.talk()

"""
output:

Hi I am  
My age is 0
My marks are 0
----------------------------------
Hi I am  Chandra
My age is 36
My marks are 100


"""