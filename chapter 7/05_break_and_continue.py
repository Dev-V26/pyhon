
for i in range(100):    
    if i == 29:  
       break  # Exit the loop when i is 29
    print(i)
print("Loop ended at 29")





for i in range(100):
    if i == 29:
        continue  # Skip the rest of the loop when i is 29 because of the continue statement
    print(i)
print("Loop completed, skipped 29")


for i in range(20):
    pass  # This does nothing, just a placeholder