#1.
def make_shirt(size, message):
    print(f"The size of the shirt is {size} and the message on the shirt is \"{message}\"")

 
make_shirt("medium", "Go Team")                  # 1a
make_shirt(message="Hello World", size="small")  # 1b

#2
def make_shirt2(size="large", message="I love Python"):
    print(f"The size of the shirt is {size} and the message on the shirt is \"{message}\"")

make_shirt2()                  
make_shirt2(size="medium")     
make_shirt2(...)

#3.
def describe_city(city, country="UK"):
    print(f"{city} is in {country}.")
describe_city("London")              
describe_city("York")               
describe_city("New York", "USA")     

#4
def city_country(city, country):
    return f"{city}, {country}"
print(city_country("London", "UK"))
print(city_country("New York", "USA"))
print(city_country("Paris", "France"))

#5
def make_album(artist, title, songs=None):
    album = {"artist": artist, "title": title}
    if songs:
        album["songs"] = songs
    return album

print(make_album("Mac Miller", "Faces"))
print(make_album("Mac Miller", "Kids"))
print(make_album("Mac Miller", "WMWTSO"))
print(make_album("Mac Miller", "Swimming", songs=13))

#6
# 6
artist = input("Enter the artist's name (enter quit to stop): ")
title = input("Enter the album title (enter quit to stop): ")

while artist != "quit" and title != "quit":
    print(make_album(artist, title))
    artist = input("Enter the artist's name (enter quit to stop): ")
    title = input("Enter the album title (enter quit to stop): ")
#7
text_message = ["Hi", "Hello", "How are you?", "Goodbye"]

def show_messages(messages):
    for message in messages:
        print(message)

show_messages(text_message)

#8
sent_messages = []

def send_messages(messages, sent_messages):
    while messages:
        current_message = messages.pop()
        print(current_message)
        sent_messages.append(current_message)

send_messages(text_message, sent_messages)
print(text_message)
print(sent_messages)

#9
text_message = ["Hi", "Hello", "How are you?", "Goodbye"]
sent_messages = []

send_messages(text_message[:], sent_messages)
print(text_message)
print(sent_messages)

#10
def make_sandwich(*items):
    print("Making a sandwich with:")
    for item in items:
        print(f"- {item}")

make_sandwich("turkey")
make_sandwich("ham", "cheese")
make_sandwich("bacon", "lettuce", "tomato")
#11
def make_car(manufacturer, model, **car_info):
    car_info["manufacturer"] = manufacturer
    car_info["model"] = model
    return car_info

car = make_car("subaru", "outback", color="blue", tow_package=True)
print(car)

#12
import shirts
shirts.make_shirt("large", "Import 1")

from shirts import make_shirt
make_shirt("large", "Import 2")

from shirts import make_shirt as ms
ms("large", "Import 3")

import shirts as s
s.make_shirt("large", "Import 4")

from shirts import *
make_shirt("large", "Import 5")
