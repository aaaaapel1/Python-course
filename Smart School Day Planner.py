# Smart school day planner

print("===Smart school day planner===")
print("Answer 3 quick questions and I will plan your day!\n")

day = input("What day is it? (Monday to Sunday) :").strip().capitalize()
weather =input("What is the Weather? (sunny/rainy/couldy) :").strip().lower()
homework =input("Is your homework done? (yes / no) :")

print()
print(f"=== Your Plan for {day} ===")
print("-" * 35)

# topic 1 
if day in  ("Saturday", "Sunday"):
    print("Day type       : Weekend - enjoy your time!")
elif day == "Monday":
    print("Day type       : First day of the week. Pack your weekly planner.")
elif day == "Friday":
    print("Day type       : Last school day. Return library books today.")
elif day == ("Tuesday", "Wednesday", "Thursday"):
    print("Day type       : Regular school day. Stay focused!")
else :
    print("Day type       : Day not recognized, Please check the spelling.")

# Topic 2 
if weather == "sunny" and homework == "yes":
    print("After school : Head to the park - great weather and homework is done!")

 # Topic 3 
if weather == "rainy" or weather == "cloudy":
    print("Weather tip  : Pack your Umbrella - it may get wet outside")

# Topic 4
if not (homework == "yes"):
    print("Homework     : Not done yet. Finish your homework before going out!")

# Topic 5
if weather == "rainy" and not (homework == "yes"):
    print("Best plan    : Stay in, Finish your homework then watch your favourite show.")
elif weather == "sunny" and homework == "yes" and not (day in("Saturday", "Sunday")): 
    print("Best plan    : All set for a Perfect School Day - your are prepared!")
elif day in ("Saturday", "Sunday") and weather == "sunny" :
    print("Best plan    : Prefect weekend weather - head outside and have fun!")
else:
    print("Best plan    : Take it one step at a time - you have got this!")


print()
print("Plan complete! Have a wonderfull day!")