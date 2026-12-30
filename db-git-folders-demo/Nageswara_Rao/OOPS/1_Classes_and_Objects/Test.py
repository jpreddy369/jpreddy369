class Student:

    def __init__(self, name='', age=0, marks=0):
        self.name = name
        self.age = age
        self.marks = marks

    
    def talk(self):
        print('Hi I am ', self.name)
        print('My age is', self.age)
        print('My marks are', self.marks)


# s1 = Student('Chandra', 36, 100)
s1 = Student()
s1.talk()
