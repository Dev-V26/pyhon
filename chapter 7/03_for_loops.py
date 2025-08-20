
for i in range(5):
    print(i)

    '''output:
0
1
2
3
4
'''

for i in range (0,10,3):
    print(i)

'''output:
0
3
6
9
'''

l = [1,"dev","herry",3,67,8,9]  # list with mixed data types

for i in l:
    print(i)

'''output:
1
dev
herry
3
67
8
9
'''

t = (1,"dev","herry",3,67,8,9)  # tuple with mixed data types
for i in t:
    print(i)
'''output :
1
dev
herry
3
67
8
9
'''

s = "hello world"  # string
for i in s:
    print(i)
'''output :
h
e
l
l
o

w
o
r
l
d
'''

d = {"name": "dev",
    "age": 30,
    "city": "New York"
    }  # dictionary
for key in d:
    print(key, ":", d[key])
'''output:
name : dev
age : 30
city : New York
'''