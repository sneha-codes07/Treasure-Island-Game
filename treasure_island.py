print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/
*******************************************************************************''')
print("\nWelcome to TREASURE ISLAND!")
print("Make the right choices to find the treasure.. ALL THE BEST!!")
print("You are in front of a river... There are two ways to cross it")
print("1. You can cross the river using the wooden bridge that was made years ago.\n2. You can cross the river using the boat")
n = input("Enter 1 if u want to cross it by bridge and 2 if u want to wait for the boat..\n")
if n == "1":
    print("Uh oo! You fell into the river.The ropes of the bridge were broken at the end.\nGAME OVER")
elif n == "2":
    print("You have safely crossed the river! Woohoo!!!")
    print("\nNow there are two ways in front of u .. One which makes u pass throught the banana trees forest and another one makes u pass through the rose forest")
    f = input("\nEnter 1 for banana forest and 2 for rose forest\n")
    if f == "1":
        print("You safely crossed the forest and your wounds got healed too with the banana leaves")
        print("\nNow you have three doors in front of you")
        print("1. There a lion behind this door who is hungry since two months.\n2. There is fire behind this door.\n3. There are zombies behind this door.")
        d = input("\nEnter 1 for door one and likwise\n")
        if d == "1":
            print("You found the treasure.YAYY!!")
        elif d == "2":
            print("Uh oh.You got burnt and died brutal death.\nGAME OVER")
        elif d == "3":
            print("Uh oh.Zombies ate u up.\nGAME OVER")
        else:
            print("Wrong input")
    elif f == "2":
        print("Uh oh! You got poisoned thorns all over your body while passing through the rose forest.\nGAME OVER")
    else:
        print("Wrong input")

else:
    print("Wrong input")

print("Thank for taking out your precious time and playing this game.Hope you enjoyed it.")
