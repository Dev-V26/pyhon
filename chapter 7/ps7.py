n=int(input("Enter a number: "))
# here  n is represent the number of lines in the pattern
for i in range(1, n + 1):
    print("*" * i, end="")
    print()  # Move to the next line after printing each row


