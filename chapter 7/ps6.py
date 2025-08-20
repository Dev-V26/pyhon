n=int(input("Enter a number: "))
# here  n is represent the number of lines in the pattern
for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*" * (2 * i - 1), end="")
    print()  # Move to the next line after printing each row

    '''
   @here n is my row number
   @here i is my column number

   @(2*i-1)this is used for printing the number
     of stars in odd number of series

   @in print statement put ',' and then 'end=""' to 
    avoid new line after printing each row
    '''