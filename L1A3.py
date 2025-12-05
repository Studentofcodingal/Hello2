print("Select your ride (1 = Bike/2 = Car) :")
choice = int(input("Enter your choice : "))
if(choice == 1):
    print("What type of Bike?")
    print("1. Scooty\n")
    print("2. Scooter\n")
    choice2=int(input("Enter your choice 2 :"))
    if choice2 ==1:
        print("You have selected Scooty ")
    elif choice2 == 2:
        print("You have selected Scooter")

elif(choice == 2):
    print("What type of car?")
    print("1. Sedan")
    print("2. XUV")
    choice3=int(input("Enter your choice3 : "))
    if choice3 == 1:
        print("You have selected Sedan")
    else:
        print("You have selected XUV")
else:
    print("Wrong Choice!")
