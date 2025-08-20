
'''
recursive function to calculate the sum of first n natural numbers

let n=3
the sum will be 1+2+3=6
'''

def sum_natural_numbers(n):
    if n<=0:
        return 0
    else:
        return n + sum_natural_numbers(n-1)
n = int(input("Enter a natural number: "))
print("The sum of first", n, "natural numbers is:", sum_natural_numbers(n))

