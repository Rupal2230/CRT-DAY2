class new:
    a=10#static variable
    def __init__(self):
        self.name="Rupal" #instance variable
obj1=new()
obj2=new()
obj3=new()
new.a=50
print (obj1.a)