import os

def generateTable(n):
    table = ""
    for i in range(1, 11):
        table += f"{n} x {i} = {n * i}\n"
    
    # Create 'table' directory if it doesn't exist
    os.makedirs("table", exist_ok=True)
    
    with open(f"table/table_{n}.txt", "w") as f:
        f.write(table)

    print(table)

for i in range(2, 21):
    generateTable(i)
