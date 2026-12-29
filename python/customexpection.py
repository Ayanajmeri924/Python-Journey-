a=int(input("enter a number : "))
b=int(input("enter a number : "))

if(b==0):
    raise ZeroDivisionError("not allow to divide a number by zero")
else:
    print(a/b)
    