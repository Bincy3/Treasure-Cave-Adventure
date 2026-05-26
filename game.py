print("\n===TREASURE CAVE ADVENTURE===")
name = input("What's your name?\n>")
print(f"\nWelcome,{name}!\nYou find yourself at the entrance of a mysterious cave rumored to hold great treasures.")
choice = input("Do you wanna go RIGHT OR LEFT?\n>").lower()
if choice == "left":
    print("\n A gaint monster appears!!!!")
    action = input("Do you take the SWORD or RUN?\n>").lower()
    if action == "sword":
        print("you defeated the monster\n")
        print("You found a treasure chest filled with gold and jewels!......")
        print("BOOM 💥 The fake gold explodes!")
        print("GAME OVER!!!!")
    elif action =="run":
        print("You run away safely but miss out on the treasure.\n")
        print("\nSafely escaping the cave, but you can't help but wonder what could have been inside.")
    else:
        print("\nThe monster got confused by your typing....")
        print("Monster attacks you suddenly!")
        print("GAME OVER!")
elif choice == "right":
    print("\nYou find a treasure chest glowing!")
    chest = input("Do you want to OPEN it or LEAVE it?\n>").lower() 
    if chest == "open":
        print("\nYou open the chest and find a magical amulet that grants you eternal luck!")
        print("Congratulations! You win the game!")
    elif chest == "leave":
        print("\nYou decide to leave the chest alone and exit the cave safely.")
        print("Sometimes, it's better to be safe than sorry!")
    else:
        print("\nYou touched the cursed chest without opening it, and it releases a cloud of poisonous gas!")            
        print("GAME OVER!")
else:
    print("\nInvalid choice!")    

print("\nThanks for playing!")



          