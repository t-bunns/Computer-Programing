# Hw 1.c
#Tyler Bunn
#Mrs. K
#Period, 4
#11/September/2026

name_of_object= input("Enter the name of the object")
mass_kg= input("what is the mass of the object in kg")
velocity= input ("input velocity")
name_of_object_clean= name_of_object.strip().title()
mass_kg_num= float(mass_kg)
velocity_num= float(velocity)
KE_joules = 1/2 * mass_kg_num * velocity_num ** 2
KE_calories = KE_joules / 4.184
KE_ergs = KE_joules * 10**7
output_line_one= f"Kinetic Energy Report for: {name_of_object_clean}"
print(output_line_one)
output_line_three= f"Joules: \t{KE_joules} J "
#print("Joules:\t", KE_joules, "J")
output_line_four= f"Calories: \t{KE_calories} cal"