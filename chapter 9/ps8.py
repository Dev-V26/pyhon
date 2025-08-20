import os
with open("file.txt",) as file :
    content = file.read()


with open(f"this.txt", "w") as f:
        f.write(content)
