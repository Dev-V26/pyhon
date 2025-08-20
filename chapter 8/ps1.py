'''
if a < b and b < c:
    print("a is less than b and b is less than c")
'''

def greatest (a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
print(f"The greatest number is: {greatest(a, b, c)}")

greatest(0, 0, 0)
