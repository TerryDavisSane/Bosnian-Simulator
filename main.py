import random

total_children = 10000
while True:
    try:
        bombs = int(input("How many bombs do you wish to deploy on Bosnian children?: "))

        if bombs < 0:
            print("Enter a valid number of bombs")
        else:
            break

    except ValueError:
        print("Enter a valid number.")


number = random.randint (4,100)
casualties = number * bombs

remaining_children = total_children - casualties



print(f"The casualties have been counted. {casualties} Bosnian children have been killed.")
print(f"There are {remaining_children} remaining children.")

while remaining_children > 0:
    answer = input("Do you wish to bomb more children? (Y/N): ").upper()
    if answer == "Y":
        while True:
            try:
                bombs = int(input("How many bombs do you wish to deploy on Bosnian children?: "))

                if bombs < 0:
                    print("Enter a valid number of bombs")
                else:
                    break

            except ValueError:
                print("Enter a valid number.")


        print("Enter a valid number of bombs.")
        number = random.randint(4, 100)
        casualties = number * bombs

        if casualties > remaining_children:
            casualties = remaining_children

        remaining_children = remaining_children - casualties

        print(f"The casualties have been counted. {casualties} Bosnian children have been killed.")
        print(f"There are {remaining_children} remaining children.")

        if remaining_children == 0:
            print("Peacekeeping Mission Successful!")

    if answer == "N":
        print("You have been executed by George Bush.")
        break
