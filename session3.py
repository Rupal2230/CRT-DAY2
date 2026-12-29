#WAP to return multiple value at a time
def arithmatic(): #called function
    add=val1+val_2
    sub=val1-val_2
    multiplication=val1*val_2
    division=val1/val_2

    return add,sub,multiplication,division

val1 =int(input("enter value 1:"))
val_2 =int(input("enter value 2:"))
result=arithmatic(val1,val_2)#value function
print(result)
