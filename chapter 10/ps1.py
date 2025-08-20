class  programers:
    company = "Microsoft" # class attribute
    def __init__(self, name, salary, address):
        self.name = name
        self.salary = salary
        self.address = address


p = programers("dev", 1200000, "USA")
p.address = "india" # instance attribute
print(p.company, "\n", p.name, "\n", p.salary, "\n", p.address)

    