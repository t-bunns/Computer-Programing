#6Tyler Bunn
# Computer Programing, period. <4>
# Assignment Homework 6
# 13 November 2026

dinner_people = float(input("Enter the number of people in your dinner group: "))

if dinner_people > 8:
    print("You will have to wait for a table.")
elif dinner_people <= 0 or dinner_people != int(dinner_people):
    print("That number does not make sense")
else:
    print("Your table is ready")

#2
number = float(input("Enter a number: "))
if number != int(number):
    print("That is not a multiple of 10")
elif number % 10 == 0:
    print("That is a multiple of 10")
else:
    print("That is not a multiple of 10")

#3
pizza_toppings= (input("Enter a topping, enter quit to stop"))
while pizza_toppings != "quit":
    print(f"You just added a {pizza_toppings}")
    pizza_toppings= input("Enter a pizza topping")


#4
age = input("Enter your age, enter quit to stop: ")
while age != "quit":
    age = float(age)
    if age < 0:
        print("Invalid age")
    elif age < 3:
        print("Your ticket is free")
    elif age >= 3 and age <= 12:
        print("Your ticket is $10.")
    else:
        print("Your ticket is $15.")
    age = input("Enter your age, enter quit to stop: ")

#5
finished_sandwiches = []
sandwich_orders=["PBJ","pastrami","Godfather","pastrami","Turkey and Provolone","pastrami"]

#6
print("The deli has run out of pastrami")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")

while sandwich_orders:
    x=sandwich_orders.pop()
    print(f"I made your {x} sandwich")
    finished_sandwiches.append(x)
print(f"These sandwiches were made: {finished_sandwiches}")


#7
dream_vacations= input("Enter your dream vacation")
location = input("What location do you want your vacation to be in?")
budget = input("What is your budget for this vacation?")
hotel = input("What is your dream hotel for this vacation?")
print(f"Your dream vaction results are {dream_vacations}, {location}, {budget}, {hotel}")

