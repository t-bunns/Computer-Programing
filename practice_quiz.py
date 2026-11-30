pizza_topping = (input("Enter a topping, to stop enter quit"))
while pizza_topping != "quit":
    print(f"You just added {pizza_topping}")

age = input("Enter your age")
while age != "Stop":
    age = input("Enter your age")
    if age < 0:
    print("your ticket is free")
    if age >= 3 and age <= 12:
        print("Your ticket is $10")
    if age > 12:
        print("Your ticket is $15")
sandwich_orders = ["PBJ", "Godfather", "Turkey and Provolone"]
finished_sandwiches = []
while sandwich_orders:
    x = sandwich_orders.pop()
   print(f"I made your {x} sandwich")
sandwich_orders = ["PBJ", "Godfather", "Turkey and Provolone", "pastrami", "pastrami", "pastrami"]
while "pastrami" in sandwich_orders == True:
    sandwich_orders.remove("pastrami")
dream_vacation= input("Enter your dream vacation")
hotel= input("What hotel would you like to stay at?")
amenities= input("What amenities would you like at your hotel?")
print(f"Your dream vaction is {dream_vacation}, you will want to be staying at {hotel}, it will have {amenities}, and you will enjoy it")