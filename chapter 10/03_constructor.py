class Employee:
    language = "python"
    salary = "1200000"
    age = "21"


    def __init__(self, name , language, salary, age): # init is dunder method
        self.name = name
        self.language = language
        self.salary = salary
        self.age = age
        print("Employee object created")
       


dev = Employee("dev", "javascript", 1400000, "21")
print(dev.name,"\n",dev.language,"\n",dev.salary)
parth = Employee("parth", "python", 1200000, "22")
print(parth.name,"\n",parth.language,"\n",parth.salary)
