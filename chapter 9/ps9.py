with open("file.txt",) as file :
    content_of_file = file.read()


with open(f"this.txt", "r") as f:
    content_of_this = f.read()

if (content_of_file == content_of_this):
    print("The contents of the files are the same.")
else:
    print("The contents of the files are different.") 