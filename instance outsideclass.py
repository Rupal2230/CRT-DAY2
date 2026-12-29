#declaring instance variable outside a class by using object
class new:
    def __init__(self):#constructor
        self.s_name="Rupal"
        self.s_roll_no=45 #declaring a instance variable inside a class
    def getdata(self):
        self.s_mb = 123456789 #declaring instance variable inside a class

obj=new()
obj.getdata()
del obj.s_mb
obj.s_branch = "CS" #adding instance variable by using object
print(obj.__dict__)