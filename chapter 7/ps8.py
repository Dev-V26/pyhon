n=int(input("Enter a number: "))
for i in range(1, n + 1):
    if(i==1 or i ==n):        # Print full row of stars for the first line
        print("*" * n, end="") # print full row of stars for last line
    else:
        print("*" , end="") # left star
        print(" " * (n-2), end="") # middle spaces
        print("*" , end="") # right star
    print("")

