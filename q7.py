class college:
    collegename="sipna"
    def __init__ (self):
        self.studentname="rupal"
principal=college()
teacher=college()
accountant=college()
print("principal=", principal.collegename,"  ",principal.studentname)
print("teacher=", teacher.collegename,"  ",teacher.studentname)
print("accountant=", accountant.collegename,"  ",accountant.studentname)
college.collegename="HBD"
principal.studentname="rewa"
print("principal=", principal.collegename,"|",principal.studentname)
print("teacher=", teacher.collegename,"|",teacher.studentname)
print("accountant=", accountant.collegename,"|",accountant.studentname)