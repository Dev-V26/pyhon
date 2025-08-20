
friends = ["dev", "apple", 3, 34.5, True, "banana"]
'''          0     1      2    3      4       5
            -6    -5     -4   -3     -2      -1     '''

print(friends)  # Output: ['dev', 'apple', 3, 34.5, True, 'banana']
print(friends[1])  # Output: apple
friends[1] = "BMW"
print(friends[1])  # Output: BMW

'''
unlike strings, lists are mutable,
meaning you can change their content
'''

print(friends[1:2])