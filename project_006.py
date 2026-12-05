import random

print("Welcome to the game" + "\n")
name = input("What is your name? ")

print("It's a rock paper scissors game" + "\n")
print("A person that collect 3 points win!" + "\n")
print(name + " vs ME")
isReady = input("Are you ready? (Y/N): ")

if isReady == "Y":
    userWeapon = input("Choose your weapon (R-P-S): ")

    if userWeapon == "R":
        userWeaponNumber = 1
    elif userWeapon == "P":
        userWeaponNumber = 2
    elif userWeapon == "S":
        userWeaponNumber = 3
    else:
        print("invalid char")
        userWeaponNumber = None

    if userWeaponNumber is not None:
        cpuWeapon = random.randint(1, 3)

        if cpuWeapon == 1 and userWeaponNumber == 1:
            print("Draw! Both chose Rock.")
        elif cpuWeapon == 2 and userWeaponNumber == 2:
            print("Draw! Both chose Paper.")
        elif cpuWeapon == 3 and userWeaponNumber == 3:
            print("Draw! Both chose Scissors.")

        elif cpuWeapon == 1 and userWeaponNumber == 3:
            print("you lose")
        elif cpuWeapon == 2 and userWeaponNumber == 1:
            print("you lose")
        elif cpuWeapon == 3 and userWeaponNumber == 2:
            print("you lose")

        elif cpuWeapon == 1 and userWeaponNumber == 2:
            print("you win")
        elif cpuWeapon == 2 and userWeaponNumber == 3:
            print("you win")
        elif cpuWeapon == 3 and userWeaponNumber == 1:
            print("you win")

elif isReady == "N":
    print("OK  We can play another time ")

else:
    print("Invalid char")