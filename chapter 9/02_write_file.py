string1 = input("Enter the your data: ")

f = open("file.txt", "w")
f.write(string1)
f.close()