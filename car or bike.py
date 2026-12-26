choice = int(input("Car(1) or bike(2) "))
if choice == 1:
    print("You chose Car !")
    choicecar = int(input("Sedan - 5 seats (1) or Suv - 7 seats (2)"))
    if choicecar == 1:
        print("You chose the Sedan!")
    else:
        print("You chose the Suv")
elif choice == 2:
    print("You chose to take a bike")
    choicebike = int(input("Scooter - 60 km/h (1) or Mountain bike - 40 km/h (2)"))
    if choicebike == 1:
        print("You chose to use the scooter!")
    else:
        print("You chose to use the mountain bike!")
else:
    print("<-<-<-<Input Error>->->->")
    print("Please reenter your answer")