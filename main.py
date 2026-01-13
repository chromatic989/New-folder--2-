def iev(n):
    if (n ^ 1 == n+1):
        return True
    else :
        return False
    
number = int(input("enter a number"))

if iev(number):
    print(number,"is even")

else:
    print(number,"is odd")