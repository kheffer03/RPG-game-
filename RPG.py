import random
#hunt function to make my life easier lol

#main menu
def main_menu():
    main = input(">:Hunt\n"
          ">:Rest\n"
          ">:Stats\n"
          ">:Quit")
    return main


#enemy Hitpoints
enemies = {
    "sheep": 5,
    "goblin": 10,
    "orc": 50,
    "Orc_King": 100,
    "lucifer": 250,
    "dragon": 500,
    "unicorn": 1000
}

enemy_weights = {
    "sheep": 50,      # common
    "goblin": 25,     # common
    "orc": 10,        # less common
    "Orc_King": 5,    # rare
    "lucifer": 2,     # very rare
    "dragon": 1,      # super rare
    "unicorn": 0.5    # mythical
}



classes_stats = {
    "warrior": {"HP": 60, "ATK": 5},
    "mage": {"HP": 200, "ATK": 1},
    "bandit": {"HP": 100, "ATK": 4},
    "viking": {"HP": 80, "ATK": 4.5}
}


classes = ["warrior", "mage",  "bandit", "viking"]

#sub stats
gold = 0
rest_count = 0

def hunt():
    global player_HP, gold, rest_count

    enemy = random.choices(
        population=list(enemies.keys()),
        weights=list(enemy_weights.values()),
        k=1
    )[0]

    enemy_hp = enemies[enemy]
    print(f"\nYou went hunting and encountered a {enemy} with {enemy_hp} HP!")

    while enemy_hp > 0 and player_HP > 0:
        damage = random.randint(1, 5) * player_ATK
        enemy_hp -= damage
        print(f"You hit the {enemy} for {damage} damage! It has {max(0, enemy_hp)} HP left.")

        if enemy_hp <= 0:
            reward = random.randint(5, 20)
            gold += reward
            print(f"You defeated the {enemy}! You earned {reward} gold.")
            rest_count += 1
            break

        enemy_attack = random.randint(3, 12)
        player_HP -= enemy_attack
        print(f"The {enemy} hits back for {enemy_attack} damage! You have {max(0, player_HP)} HP left.")

        if player_HP <= 0:
            print("You have been defeated in battle... Game Over.")
            quit()

    input("\nPress Enter to continue...")




print("hello welcome to Kian's RPG!")

while True:
    Choice_1 = input("Please enter your desired class!\n>:Warrior\n>:Mage\n>:Bandit\n>:Viking\n>:Enter:").lower()
    if Choice_1 not in classes:
        print("Please enter a valid class!")
        continue
    else:
        break

input(f"you chose a {Choice_1}\ndo you want to know your stats?")
stats = classes_stats[Choice_1]
print(f"Here are your stats:\n>:HP {stats['HP']}\n>:ATK {stats['ATK']}")

player_HP = classes_stats[Choice_1]["HP"]
player_ATK = classes_stats[Choice_1]["ATK"]
if player_HP <= 0:
    quit()

print(">:HP = the number of damage you can recieve if you have 0 HP you lose/game over"
      "\n>:ATK = the random number of damage you will do the enemy*your characters damage")

choice_2 = input("Press enter to continue...(the game will start!)")

print("you wake up in a carriage full of old men. You dont know where you are or how you got there")
print("the carriage is going down a hill slowly")
choice_3 = input("Press L to look around").lower()
if choice_3 == "l":
    print("its dark, your in a wooded forest and hear wolves growling")
    print("you look in in the sky and see a big dark shadow....")
else:
    print("you look in in the sky and see a big shadow....")

print("Oi! Says the carriage rider, we are here!")
choice_4 = input("Press l to leave the carriage").lower()
if choice_4 == "l":
    print("you leave the carriage quickly, your feet and hands are bound")
else:
    print("the guard forces you to leave the carriage")
    player_HP -= 1
    print(f"you now have {player_HP} HP left stop pratting around!")

print("you have been ordered to execution")
choice_5 = input("Press r to try and run away").lower()
if choice_5 == "r":
    print("the archer shoots you as you run away. Your dead")
    quit()
else:
    print("you go along with the execution")
input("press Enter to continue...")

print("someone yells dragon!!!!!")
choice_6 = input("Press b to get someone to untie you and try and fight or press r to run").lower()
if choice_6 == "b":
    choice_7 = input("Press anything to throw a rock").lower()
    if choice_7 == "":
        rock_damage = random.randint(1, 5)*player_ATK
        dragon_hp = enemies["dragon"]
        dragon_damage_1 = dragon_hp - rock_damage
        print(f"you throw a rock at the dragon ")
        print(f"the dragon has {dragon_damage_1} health left!")
        print("you have some serious courage")
        print("the dragon breath fire at you your character is now permantly damaged by fire")
        dragon_damage = random.randint(25, 60)
        player_HP = player_HP - dragon_damage
        print(f"the dragon did {dragon_damage} damage you now have {player_HP} HP left")
        if player_HP <= 0:
            quit()

    elif choice_7 == "r":
        print("you seek shelter")

if choice_6 == "r":
    print("you seek shelter")

choice_8 = input("Press enter to run like the wind")
if choice_8 == "":
    print("you found shelter")
else:
    print("you found shelter")

print("you bump into a knight and he takes you away to the local village!")
if choice_6== "b":
    print("Everyone is in shock your burnt to a crisp!")
    print("the local doctor gives you a medical brew")
    player_HP += 75
    print(f"the medical brew has given you 75 HP! you now have {player_HP} HP left but your still burnt.....")
elif choice_6 == "r":
    print("did you see that dragon said everyone!")

print("Well done you made it past the first stage welcome to the local village!\n"
      "here you can buy supplies, hunt or rest (you can only rest once every two hunts)")

# --- Main Menu Function ---
def main_menu():
    choice = input(
        "\nMain Menu:\n"
        ">: Hunt\n"
        ">: Rest\n"
        ">: Info\n"
        ">: Quit\n"
        "Enter choice: "
    ).lower()
    return choice


# --- Game Loop ---
while True:
    choice_9 = main_menu()

    if choice_9 == "hunt":
        print("You are hunting...")
        rest_count += 1
        print(hunt())
        #battle function to be made with hunting using random


    elif choice_9 == "info":
        print(f"\nYou have {player_HP} HP!")
        print(f"You have {player_ATK} ATK!")
        print(f"You have {gold} gold!")

    elif choice_9 == "rest":
        if rest_count < 2:
            print("You can only rest after at least 2 hunts!")
        else:
            player_HP += 50
            rest_count = 0  # reset
            print(f"\nYou have rested!")
            print(f"You gained 50 HP and now have {player_HP} HP.")
        input("Press Enter to continue...")

    elif choice_9 == "quit":
        print("Thanks for playing!")
        break

    else:
        print("Invalid choice. Try again.")


