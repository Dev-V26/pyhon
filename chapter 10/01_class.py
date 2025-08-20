class Employee:
    language = "python"
    salary = "1200000"
    age = "21"


""" name , language , salary , 
    age all are collade attributes"""

dev = Employee()
print (dev.language, "\n", dev.age)

john = Employee()
john.language = "Javascript" # this is called instance attribute
print (john.salary, "\n", john.language)

"""here dev is object of class Employee 
and john is another object of class Employee 
"""



"""
here salary , language , age all are
collade attributes as they belong to the class Employee
"""