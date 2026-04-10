age = int(input("How old are you? "))

if age < 0 or age > 120:
    print("Invalid age! ")
elif age >= 65:
    print("Your ticket will be $10. ")
elif age >= 18:
    print("Your ticket will be $15.")
elif age >= 13:
    print("Your ticket will be $12")
elif age >= 5:
    print("Your ticket will be $8")
else:
    print("Your ticket is free!")
    