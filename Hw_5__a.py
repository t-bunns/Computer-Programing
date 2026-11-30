# Tyler Bunn
# Computer Programing, period <4>
# Assignment Homework 6
# 13 November 2026
 
# 1
dinner_people = float(input("Enter the number of people in your dinner group: "))
 
if dinner_people <= 0:
    print("That number does not make sense")
elif dinner_people != int(dinner_people):
    print("That number does not make sense")
elif dinner_people > 8:
    print("You will have to wait for a table.")
else:
    print("Your table is ready")
 
# 2
number = float(input("Enter a number: "))
 
if number != int(number):
    print("That is not a multiple of 10")
elif number % 10 == 0:
    print("That is a multiple of 10")
else:
    print("That is not a multiple of 10")
 
# 3
pizza_toppings = input("Enter a topping, enter quit to stop: ")
while pizza_toppings != "quit":
    print(f"I will add {pizza_toppings} to your pizza")
    pizza_toppings = input("Enter a topping, enter quit to stop: ")
 
# 4a conditional test
age = input("Enter your age, enter quit to stop: ")
while age != "quit":
    age = float(age)
    if age < 0:
        print("Invalid age")
    elif age < 3:
        print("Your ticket is free")
    elif age <= 12:
        print("Your ticket is $10.")
    else:
        print("Your ticket is $15.")
    age = input("Enter your age, enter quit to stop: ")
 
# 4b active variable
active = True
while active:
    age = input("Enter your age, enter quit to stop: ")
    if age == "quit":
        active = False
    else:
        age = float(age)
        if age < 0:
            print("Invalid age")
        elif age < 3:
            print("Your ticket is free")
        elif age <= 12:
            print("Your ticket is $10.")
        else:
            print("Your ticket is $15.")
 
# 4c break
while True:
    age = input("Enter your age, enter quit to stop: ")
    if age == "quit":
        break
    age = float(age)
    if age < 0:
        print("Invalid age")
    elif age < 3:
        print("Your ticket is free")
    elif age <= 12:
        print("Your ticket is $10.")
    else:
        print("Your ticket is $15.")
 
# 5 and 6
sandwich_orders = ["PBJ", "pastrami", "Godfather", "pastrami", "Turkey and Provolone", "pastrami"]
finished_sandwiches = []
 
print("The deli has run out of pastrami")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")
 
while sandwich_orders:
    x = sandwich_orders.pop()
    print(f"I made your {x} sandwich")
    finished_sandwiches.append(x)
 
print("These sandwiches were made:")
for sandwich in finished_sandwiches:
    print(sandwich)
 
# 7
dream_vacations = []
answer = input("If you could visit one place in the world, where would you go? Enter quit to stop: ")
while answer != "quit":
    dream_vacations.append(answer)
    answer = input("If you could visit one place in the world, where would you go? Enter quit to stop: ")
 
print("Dream vacation results:")
for place in dream_vacations:
    print(f"Someone wants to go to {place}")