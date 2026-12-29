#WAP to remove duplicate characters
name="rupalwankhade"
newname=""#rupalwnkhde
for i in name: #i=0
    if i not in newname:
        newname+= i
print(newname)