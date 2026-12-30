class Sample:
    
    def __init__(self):
        self.x = 10
    
    def modify(self):
        self.x += 1

s1 = Sample()
s2 = Sample()

print('x in S1 is: ', s1.x)
print('x in S2 is: ', s2.x)

s1.modify()
print('x in S1 is ', s1.x)
print('x in S2 is: ', s2.x)


""" 
output:

x in S1 is:  10
x in S2 is:  10
x in S1 is  11
x in S2 is:  10

"""







""" 
The varaibles which are written inside a class are of 2 types.

    Instance Variables
    Class Variables or Static Variables

Instance Variables:
    Instance Variables are teh variables whose separate copy is created in evry instance/object.
    For example, if 'x' is an instance variable and if we create 3 instances, there will be 3 copies of 'x' in these 3 instances
    When we modify the copy of 'x' in any instance, it will not modify the other two copies.

"""