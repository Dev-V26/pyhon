class Employee:
    language = "python"
    salary = "1200000"
    age = "21"

    def getinfo(self):
        print(f"the language is {self.language} and the salary is {self.salary}")


# dev = Employee()
# print (dev.language, "\n", dev.age)

john = Employee()
john.language = "Javascript" # this is called instance attribute
# print (john.salary, "\n", john.language)

john.getinfo()  
