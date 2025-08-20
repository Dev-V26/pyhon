def pattern(n):
     if n==0:
         return
     print("*" * n)
     pattern(n-1)   
pattern(5)


"""
if n is not 0 , and if n is 0 then it will return nothing
then it will print * n times and call itself with n-1
it will continue till n becomes 0
"""
