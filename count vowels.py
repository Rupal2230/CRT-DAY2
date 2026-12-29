name="rupalwankhade"
vowels=0
consonants=0
data=['a','e','i','o','u']
for i in name:
    if i in data:
        vowels+=1
    else:
        consonants+=1
print("count of Vowels=", (vowels))
print("Consonants=",(consonants))