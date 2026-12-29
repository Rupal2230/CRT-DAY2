#reverse string using for loop
name="rupalwankhade"
     #12345678910111213
length=len(name)#13
#for(ini ; condition ; inc/dec)
for i in range(length-1,-1,-1):
    print(name[i],end="")