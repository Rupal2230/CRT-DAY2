class new:
    def __init__(self):#contructor declared
        print("constructor always execute first")
    def show (self):#member fucntion iside of class
        print("Welcome to class level")

obj = new()#creating an object
obj.show()#print(obj)
obj1=new()
obj1.show()
