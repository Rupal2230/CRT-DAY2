#WAP to enter day name and check it is weekend or working day
day=input("enter any day:")
print(day.lower())
if day=="saturday" or day=="sunday":
    print("Weekend")
else:
    print("weekday")