stars = {
    "Sun":
        { "x": 0,
            "y":0,
            "luminosity":1.0, 
            "mass": 1.0
        },
    "Sirius": {"x":-1.6,
                "y": 8.1,
                "luminosity": 25.4,
                "mass": 2.06, 
            },
    "Bright Star": {"x":1,
                    "y": 2,
                    "mass" :3,
                    "luminosity": 5   
                    }
}
total_mass= 0
for star in stars:
    print(stars[star])
    print(stars[star]["luminosity"])
    #I don't understand line ^^^
    total_mass += stars[star]["mass"]
average_mass= total_mass/len(stars)
print(str(average_mass))


starLookUp= input("What star do you want to look up?")
starLookUp.strip().title()
if starLookUp in stars:
    for quality in stars[starLookUp]:
        print(starLookUp)
        print(str(quality)+":\n"+str(stars[starLookUp][quality])+"\n")
       
else:
    print("print star not found")
mass_new_key= 0.122
stars[input("New star: ")]={"x":int(input("Enter X value: ")), "y":int(input("Enter Y value: ")), "luminosity":int(input("Enter luminosity value: ")), "mass":int(input("Enter mass of star: "))}

for star in stars:
    print(stars[star])
    print(stars[star]["luminosity"])
    total_mass += stars[star]["mass"]
average_mass= total_mass/len(stars)
print(str(average_mass))

del stars["Bright Star"]
print(str(len(stars)))

observationLog=[{"Star":stars[0], "night":1, "Clear sky":True},{"Star":stars[1], "night":4, "Clear sky":False},{"Star":stars[2], "night":3, "Clear sky":True}]


for i in len(observationLog):
    for j in range(3):
        finalPrint=""
        finalPrint+=str(observationLog[i][j])
#or this
        
print(finalPrint)

 #create a variable equal to zero and check to see if ever luminosity is bigger