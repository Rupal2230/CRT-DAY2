class hod:
    def __init__(self,name,mobile,email): #parameters are declared as variables
        self.name=name
        self.mobile=mobile
        self.email=email

    def show(self): #variable assigned for values 
        print("name = ",self.name)
        print("email = ",self.email)
        print("mobile = ",self.mobile)
obj=hod("Rupal",12345678,"rupal@gmail.com")
obj.show()
        