class Demo:
    a=4



o = Demo()
print(o.a) ## print class attribute
o.a=0
print(o.a)  ## print instance attribute
print(Demo.a)