#Bunn, Tyler
#Computer Programming, period 4
#Assignment 2b
#September 18, 2026

alienColor= 'green'
if  alienColor == 'green':
    print("player earns 5 points")
    alienColor= 'yellow'
    print("player earns 10 points")
    alienColor= 'red'
    print("player earns 15 points")


age = int(input("Please, enter your age: "))

if age < 2:
    print("The person is a baby")
elif age < 4:
    print("The person is a toddler")
elif age < 13:
    print("The person is a kid")
elif age <20:
    print("The person is a teen")
elif age < 65:
    print("The person is an adult")
else:
    print("The person is an elder")

usernames = ['admin', "tyler", "james", "michael", 'sarah']
if "admin" in usernames:
    print("Hello admin, would you like to see a status report?")
else:
    print("Hello user, thank you for logging in again.")
