f = open ("file.txt")
print(f.read())
f.close()

# this can be written useing with statement like this:
with open("file.txt") as f:
    print(f.read())


# you dont have to clouse file by using this method