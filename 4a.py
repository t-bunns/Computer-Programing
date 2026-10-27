#Bunn, Tyler
# Computer Programming period 4
#Assignment: 4a
#10/26/26
aboutMe = {"name":"Tyler Bunn",
"age":"16",
"favfood":"oyster",
"hairColor":"blonde",
"favsubject":"coding",
"favsweet":"Sweet Rose Mint Chip",
"favHobbies":["entreprenurship","running"],
"likeCoding":"True",

}
my_name= input("Enter your name")
phone_number= input("Enter your phone number")

phonebook ={
"John":"1 310 321 2904",
"Jack":"1 310 210 4390",
"Jill":"1 978 211 1118",
}

phonebook[my_name]= phone_number

words={
"gospel":"good news",
"theology":"the study of Christinity",
"war":"the fight with another entity through physical force",
"colony":"subsidiary of a bigger country away from the mother country",
"treaty":"agreement on policy between two entities",
}

for k,v in words.items():
    print(f"{k}\n")
    print(f"{v}\n")
#need help with the new line while printing them all at once, unless you want me to print it all manually.




rivers={
'nile': 'Egypt',
'la':'USA',
'Rhine':'France'}

for river, country in rivers.items():
    print(river)
    print(country)
    print(f"Go to the {river} in {country}")

person0= {"first name": "Ty",
          "last name": "Bunn",
          "color":"blue",
          "birth month" : "December"}
person1= {"first name": "Ja",
          "last name":"Bunn",
          "color":"yellow",
          "birth month":"April"}
person2 = {"first name":"Be",
           "last name" : "Bunn",
           "color":"blue",
           "birth month":"April"}
person3 ={"first name": "Jo",
          "last":"Bunn",
          "color":"green",
          "brith month":"April",

}

people= [person0, person1, person2, person3]