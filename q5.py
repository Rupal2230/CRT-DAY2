v=['a','e','i','o','u']
w=input("Enter any string:")
found=[]
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print('found vowels:',found)
print('unique vowels:',len(found),'from the given word=',w)