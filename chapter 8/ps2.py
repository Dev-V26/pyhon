'''
celsius to fahrenheit conversion

f = (c * 9/5) + 32
'''

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
c = float(input("Enter temperature in Celsius: "))
print(f"{c} Celsius is {celsius_to_fahrenheit(c)} Fahrenheit")

celsius_to_fahrenheit(0)  # Example call to the function with 0 Celsius