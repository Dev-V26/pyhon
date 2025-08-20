"""
class calculater which can find square , cube,square root
"""

class calculator:
    def __init__(self):
        print("hello user")
    def __init__(self,n):
        self.n=n
    def square(self):
        print (f"the square of {self.n} is {self.n**2}")
    def cube(self):
        print (f"the cube of {self.n} is {self.n**3}")
    def square_root(self):
        print (f"the square root of {self.n} is {self.n**0.5}")
    @staticmethod
    def greet_user():
        print("hello user")
calculator.greet_user()
a = calculator(4)
a.square()     
a.cube()
a.square_root()