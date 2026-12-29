class new:
    #by using class name we can access static method
    @staticmethod #decorator
    def get_personal_detail(firstname,lastname):
        print("your personal detail=",firstname,lastname)
    @staticmethod
    def contact_detail(mob_no,roll_no):
        print("your contact detail",mob_no,roll_no)

new.get_personal_detail("Rupal","Wankhade")
new.contact_detail(123456789,45)