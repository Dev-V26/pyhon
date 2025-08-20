'''
convert inches to centimeters

'''
def inches_to_cm(inches):
    return inches * 2.54

inches = float(input("Enter the length in inches: "))
cm = inches_to_cm(inches)
print(f"{inches} inches is equal to {cm} centimeters.")