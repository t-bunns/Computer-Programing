# Project 1 - Z's Point of Sale System
 
# menu (names and prices are in the same order)
# the names have extra spaces1 at the end so the menu and receipt line up
names = ["Breakfast Burrito", "Cheeseburger     ", "Hot Dog          ", "Teriyaki Bowl    ",
         "Chips            ", "Fries            ", "Soda             ", "Water            "]
prices = [4.50, 4.00, 3.00, 5.00, 1.00, 2.50, 1.75, 1.50]
quantities = [0, 0, 0, 0, 0, 0, 0, 0]
menu_numbers = ["1", "2", "3", "4", "5", "6", "7", "8"]
 
tax_rate = 0.1
 
# print the menu
for i in range(8):
    print(f"{i + 1}. {names[i]} ${prices[i]}")
 
# keep taking items until the student types done
ordering = True
for turn in range(100):
    if ordering == True:
        choice = input("\nEnter an item number, or type done: ")
        choice = choice.lower()
        if choice == "done":
            ordering = False
        elif choice in menu_numbers:
            for n in range(8):
                if choice == menu_numbers[n]:
                    quantities[n] = quantities[n] + 1
                    print(f"Added {names[n]}")
        else:
            print("That's not on the menu, try again")
 
# print the receipt
print("\nItem             \tQuantity\tBase Amount\tTotal Amount")
print("----             \t--------\t-----------\t------------")
 
total_items = 0
total_base = 0
total_cost = 0
 
for n in range(8):
    if quantities[n] > 0:
        base = quantities[n] * prices[n]
 
        # food (spots 0-3) has no tax, sides and drinks (spots 4-7) 10% tax
        if n >= 4:
            tax = base * tax_rate
        else:
            tax = 0
        total = base + tax
 
        print(f"{names[n]}\t{quantities[n]}\t${base}\t${total}")
 
        total_items = total_items + quantities[n]
        total_base = total_base + base
        total_cost = total_cost + total
 
print(f"TOTAL            \t{total_items}\t${total_base}\t${total_cost}")
 
# payment
print("\nHow are you paying? 1 = Cash, 2 = Cub Cash")
payment = input("Enter 1 or 2: ")
 
if payment == "1":
    cash_text = input(f"Your total is ${total_cost}. Enter cash given: $")
    cash = float(cash_text)
    if cash >= total_cost:
        change = cash - total_cost
        print(f"Your change is ${change}")
        print("Thank you!")
    else:
        print("That's not enough cash")
elif payment == "2":
    balance = 100 - total_cost
    print("Thank you for using Cub Cash!")
    print(f"Your remaining balance is ${balance}")
else:
    print("That's not a payment option")