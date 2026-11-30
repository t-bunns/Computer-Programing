# Tyler Bunn
# Computer Programing, period. <4>
# Assignment Homework 6
# 13 November 2026

dinner_people = int(input("Enter the number of people in your dinner group: "))

if dinner_people >= 8:
    print("You will have to wait for a table.")
elif dinner_people < 0:
    print("That number does not make sense")
else:
    print("Your table is ready")

#2
number = int(input("Enter a number: "))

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
while age != "Stop":
    age = int(input("Enter your age: "))
    if age < 0:
        print("Invalid age")
    elif age < 3:
        print("Your ticket is free")
    elif age >= 3 and age < 12:
        print("Your ticket is $10.")
    else:
        print("Your ticket is $15.")

#5
finished_sandwiches = []
sandwich_orders=["PBJ","Godfather","Turkey and Provolgone"]
while sandwich_orders == True:
    x=sandwich_orders.pop()
    print(f"I made your {x} sandwich")
    

#sandwich_orders1 list htat has pastrami three times
sw_orders=["PBJ","pastrami","Godfather","pastrami","Turkey and Provolone","pastrami"]
while "pastrami" in sw_orders:
    sw_orders.remove("pastrami")

#ask the user for a few minpust about their fav vacation and print them out as formatted strings






#7
dream_vacations= input("Enter your dream vacation"),
location= input("What location do you want your vacation to be in?")
budget= input(print("What is your budget for this vacation?"))
hotel= input(print("What is your dream hotel for this vacation?"))
print(f"Your dream vaction results are {dream_vacations}, it we be at {location}, it will cost {budget}, and you will be staying at {hotel}")