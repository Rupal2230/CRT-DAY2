#how many types of arguements we pass in function?
#4 type : positional ,variable lenght ,keyword ,default
#1.positional argurment

def info(firstname,lastname):
    print(firstname)
    print(lastname)
info("rupal","Wankhade")
#positions are fixed of arguements

#2.keyword arguement
def info(firstname,lastname):
    print(firstname)
    print(lastname)
firstname="rupal"
lastname="Wankhade"
info(firstname,lastname)

#3.default arguement
def cityname(city="banglore"):
    print(city)
cityname("mumbai")
cityname("pune")
cityname()

#Variable length arguements

def citynames(*name):
    print(name)
citynames("pune", "nagpur","mumbai", "goa")
