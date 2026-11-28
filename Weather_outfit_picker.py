# Part 1 
temperature = int(input("What is today's temperature :  "))

#Part 2 
if temperature < 20:
    outfit = "jacket"
    print("It is cold today")
    print("wear a", outfit)
else:
    outfit = "t-shrit"
    print("It is warm today")
    print("Wear a", outfit)

#Part 3 

is_raining = input("Is it raining (yes/no)  :  ")

#Part 4 

if is_raining == "yes":
    print("Bring an Umbrella!")

#Part 5 

wind_speed = int(input("Enter the wind speed in Km/h :  "))

#Part 6 

if wind_speed > 30:
    needs_windbreaker = "Yes"
    print("It is windy today.")
    print("Wear a windbreaker over your ", outfit)
else:
    needs_windbreaker = "No"
    print("It is calm today.")
    print("No windbreaker needed over your ", outfit)

#Part 7 

puddles = input("Are there puddles on the ground (yes/no) :  ")

if puddles == "yes":
    shoes = "boots"
    print("The ground is wet")
    print("Wear", shoes)
else:
    shoes = "sneakers"
    print("The ground is dry")
    print("Wear your ", shoes)

#Part 8

print("")
print("Weather check complete!")

print("===== WEATHER OUTFIT PICKER =====")
print("Temperature", temperature)
print("Outfit", outfit)
print("Raining", is_raining)
print("Windbreaker Needed", needs_windbreaker)
print("Shoes chosen", shoes)
print("=================================")