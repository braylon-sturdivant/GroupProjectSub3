"""
    C.S.C.I. Group Project Submission 2
    - Text adventure game.
"""
 # save_1.py
#save is how checkpoints are kept----------------------------------------------+
save = 0
SAVES = 100
#+-----------------------------------------------------------------------------+
def restart_check() -> int:
    """
    restart_check is a function that will ask the user if they would like to 
    retsrat from their last save or restart from the begging wiht the choice of 
    y or n.

    input "texts" gathers a str input and if it is not "y" or "n" it will prompt
    the user the checkpoint questions again.

    the global allows the save to be adjusted in the global scope otherwise 
    this function may not work as the saves wouldn't be able to be asjusted on
    the outer scope.
    """
    print("\nWould you like to restart form checkpoint? Y/N?")
    while True:
        texts = str(input("Would you like to continue?: ")).strip().upper()
        if texts == "N":
            return 0
        if texts == "Y":
            return save
        print("Invalid input, please type y or n")
while save <= SAVES:
    if save == 0:
        print("\n\n A car tire smashes through your window at 100mph killing you instantly." \
        "\n As everything fades black, you wake up in a new, " \
        "strange place\n with plenty of other sleeping faces.\n Startled, " \
        "you jolt yourself upright, doing so and waking the strangers in your haste.\n")
        print("You are a knight living in a castle with your brothers,"
                "In the sleep hall of the castle. \n") 
        print("“You got some nerve, scaring us all half near to death.”" \
        "\n A voice groaned through the confusion, "
        "a man holding a sheath \nin his left hand and rubbing his half open eyes." \
        "\n He closes the distance before pausing and towering over you.\n ")
        print("“Not even one day in and you\'re already causing issues."
            "He lets out a hefty chuckle What was your name again, troublemaker?\n")
        name: str = str(input())
        print(f"{name} well never heard of that name before!\n")
        print(f"well up and at it {name} daylight is wasting.\n")
        save += 1
    if save == 1:
        text: str = input("would you like to get out of bed? Y/N: ").upper()
        if text == "Y":
            print("you get out of bed and head for the dining hall.\n")
            save += 1
        elif text == "N":
            print("you go back to sleep.\n While you're sleeping a dragon " \
            "destroys your home killing you in your sleep. " \
            "\n    You Died. ")
            save = restart_check()
        else:
            print("Invalid input please input y or n.")
            save = 0
#+-----------------------------------------------------------------------------+
    if save == 2:   #checkpoint 2
        print("\n\n you enter the dining hall")
        print("There are 3 foods available")
        print("Bread", [1])        #safe     #food options
        print("Sandwich", [2])      #safe
        print("soup", [3])      #poison
        try:
            food:int = int(input())
            if food == 1 or food == 2:                     #if input is 1 - 2 continue
                print("you are well fed\n\n")
                save = 3
            elif food == 3:
                print("What you thought was soup, turned out to be a bowl of inedible" \
                " scraps in a bowl of water. \n+ Food poisoning\n\n\nYou die on the spot.")
                #if input is 3 poison = death start back at checkpoint, save = 2
                save = 2
            else:
                print("That is not on the menu try again!")
                save = 2
        except ValueError: # if value is not 1-3 replays save 2
            print("Invalid input! Please type a whoe number of 1-3!")
            save = 2

#+-----------------------------------------------------------------------------+
    if save == 3:
        #if input is != 1 -> 2
        print("\n\n would you like the leave the dining hall? Y/N?")
        text = input().upper()
        if text == "Y":
            print("\n\n\n You leave the dining hall\n")
            save = 4
        elif text == "N":
            print("You spend too much time lollygagging and a " \
            "dragon destroys the dining hall killing you in the collapse.")
            save = restart_check()
        else:
            print("Invalid input please try y or n.")
            save = 3
#+-----------------------------------------------------------------------------+
    if save == 4:
        print("\n\n\n\n\n\n You see your comrades training in the distance")
        print("\n You grab a sword crafted of maple lumber," \
        " it is finely sanded down. it does the trick for now.")
        print("That being, the sword was heavy. Much heavier than you were expecting. " \
        "Holding it was no problem, but swinging? That was where you were iffy on it," \
        " but you still headed back, lining up with your unit, awaiting further instructions."
        )
        print("\nyou lag behind a little in training as you hear chatter "
        "and laughter from your comrades.")
        print("“Pair up with another person, you will be fighting one on one in the middle."
                "First one to land three clean strikes wins.”\n")
        print("choose your opponent\n")
        print([1],": Average guy,\n")
        print([2],": Really good\n")
        print([3],": Amazing\n")
        print([4],": General's squire\n")

        opp = int(input()) #Training with Unit
        try:
            if opp == 1:
                print("You make an attempt, landing one hit before losing.")
                save = 5
            elif opp == 2:
                print("You get a lucky hit in right before losing.")
                save = 5
            elif opp == 3:
                print("You dont land any hits, the round lasted only 30 seconds.")
                save = 5
            else:
                opp = 4
                print("you lose 2-3 to a kid, -100 happiness")
                save = 5
        except ValueError: #if value is not 1-4 replays save 4
            print("Invalid input, please type a whole number of 1-4.")
            save = 4
#+-----------------------------------------------------------------------------+
    if save == 5:       #General Summons
        print("\n\n\n\nYour turn ends and you return to the outer circle. " \
        "You take a glance towards the general, his gaze being unreadable, " \
        "you're unsure how you did.\n")

        print("Your training wraps up. " \
        "Anyone who lost had to clean the barracks before doing other chores or tasks." \
        " You clean the quarters with half of the unit.\n" \
        "You finish your tasks early.")
        print("Do you patrol the streets? Y/N: ")
        text = input().upper()
        if text == "Y":
            save = 6
        elif text == "N":
            print("You decide to take a nap and the dragon lands on you in your sleep. \nYou Died")
            save = restart_check()
        else:
            print("Invalid input please input y or n.")
            save = 5
#+-----------------------------------------------------------------------------+
    if save == 6: #Kingdom Attacked by Dragon
        print("The dragon attacks the kingdom, setting village homes ablaze and crumbling " \
        "castle walls. Amidst the chaos, you see your empty barracks just below the dragon. " \
        "And even better, his back is towards you.")
        text = input("Do you run or hide?: ").upper()
        if text == "RUN":
            save += 1
            print("You make a break for it, blending into the panicked crowd. \n You eventually " \
            "make it to safety, not before taking in the sight of rubble and ash. Homes " \
            "destroyed, " \
            "land scarred, the people devastated.")
        elif text == "HIDE":
            print("You run for the barracks at breakneck speed. Simultaneously, you are spotted "
            "(being the only one running in the opposite direction) and the dragon lands on top " \
            "of you, crushing you instantly. \n     You Died.    ")
            save = restart_check()
            continue
        else:
            print("Invalid input please type run or hide")
            save = 6
#+-----------------------------------------------------------------------------+
    if save == 7:     #Decision for story plot
        print("\n\nWhat will you choose? \n[1] Stay and fight? \n[2] Run? \n[3] Nothing.")
        choice = int(input())
        if choice == 1:       #Stay and fight
            print("\n\nThe pained faces of villagers boil your blood. Choosing to stay," \
            " you steel " \
            "your resolve to bring down the dragon, and most importantly, the evil " \
            "wizard behind " \
            "all of this. \nYou look for your general..")
            save = 9 #Save continues
        elif choice == 2:        #Abandon the Kingdom
            print("\n\nScrew that,’ you say aloud and run into the forest and go into hiding, " \
            "living out the rest of your days as a hermit in hiding. You become an urban legend." \
            "\n(Game Over).")
            save = restart_check()
        elif choice == 3:        #Take in the remains
            print("\n\nYou walk around what remains of the once lively kingdom. You knew it only "
            "for a brief moment, nonetheless, the rubble sends cracks of sorrow into your heart. " \
            "\nYou bump into your unit and general. The once empty training grounds, is now, " \
            "littered with dust and scattered possessions flying off the wind.")
            save += 1
        else:
            print("\nInvaid input plese type of whole number of 1-3.\n")
            save = 7
#+-----------------------------------------------------------------------------+
    if save == 8: #Training with the General/ unit
        print("\n\nThe unit are huddled around the general as he explains the plan"
        " for tomorrow to counter attack the wizard.")
        save = 9
#+-----------------------------------------------------------------------------+
    if save == 9: #Preparation before departure
        print("\n\nYou have some extra free time; what will you do?")
        print([1],": Scavenge")
        print([2],"2: Visit town")
        print([3],"3: Train")
        print([4],"4: Nap")
        choice = int(input())
        if choice == 1: #Hospital Ruins
            print("\n\nYou scavenge for resources at the ruins of the leech house. \nTip \nYou " \
                  "found bandages and sheets!")
            save += 1
        if choice == 2: #Market
            print("\n\nYou go to the market and buy from townsfolk \n You bought " \
            "bandages and bread")
            save += 1
        elif choice == 3: #Train
            print("\n\nYou decide to stay back and train while your unit looks for" \
            " more resources for the journey.")
            save += 1
        elif choice == 4: #Sleep
            print("\n\nYou pass the time by taking a short nap. Your unit scavenges"
            " for supplies while you sit around and do nothing.")
            save += 1
        else:
            print("invalid input please type a whole number of 1-4.")
            save = 9
#+-----------------------------------------------------------------------------+
    if save == 10: #Journey to Wizard Tower
        print("\n\n\nThe next morning arrives and you all head out immediately. \nYou" \
        " travel by horseback the kingdom vanishes within minutes and you begin your "
        "(hopefully) short journey. \n You encounter a unit and they attack you head on." \
        " \nThe general gives an order, 'Split into three units or we'll be overrun! We need" \
        " to lower the enemies numbers as much possible.' Which group do you join?")
        print([1],": Left Group")
        print([2],": Middle Group")
        print([3],": Right Group")
        choice = int(input())
        if choice == 1: #Left group (without)
            print("\n\nYou join the left group in attacking the enemies ahead.")
            save += 1
        elif choice == 2: #Middle Group (with general)
            print("\n\nYou join the middle group attacking the enemies ahead.")
            save += 1
        elif choice == 3: #Right Group (without)
            print("\n\nyou join the right group attacking the enemies ahead.")
            save += 1
        else:
            print("invalid input please type a whole number 1-3.")
            save = 10
#+-----------------------------------------------------------------------------+
    if save == 11: #Final Chapter p.1 (Arrival)
        print("\n\n\nThe wizards tower is now visible in the distance past the " \
        "desolate fields.\nYou hear the air parting from above you. It's the wizard "
        "and he flies above you all, pausing above you all clearing his throat. \n'You" \
        " will be ash for meddling with my plans.' The wizard snarled, speaking down on" \
        " you all.")
        print("The wizard then retreats to his tower, cackling maniacally while spouting" \
        " how you will all fail. \nYour group comes to a halt as they wait for further" \
        " instruction from the general.")
        print([1],": Charge Tower")
        print([2],": Talk to Unit")
        print([3],": Look for items")
        choice = int(input())
        if choice == 1: #Go to Tower
            print("\n\nYou start charging on your own. Your general berates you loudly" \
            " before commanding everyone to charge. \nYou all rush towards the tower and" \
            " the wizards remaining guards block your path.")
            save += 1
        elif choice == 2: #Talk to Unit
            print("\n\nYou talk to a couple members of your unit. They are excited to make" \
            " the wizard pay for all of his crimes. You agree as well and prepare for what is" \
            " to come. \nThe General commands you all to charge and you all rush the tower")
            save += 1
        elif choice == 3: #Loot and check items
            print("\n\nYou check for anything nearby. You find nothing in the desolate open" \
            " fields.\nYou hear the general yell a command and focus on the task ahead," \
            " following your unit into battle")
            save += 1
        else:
            print("Invalid input please type a whole number of 1-3.")
            save = 11
#+-----------------------------------------------------------------------------+
    if save == 12: #Final Chapter p.2 (Reach Wizard)
        print("I never thought any of you would make it here.")
        print("The wizard prepares himself to fight you. Flipping pages he summons a" \
            " fireball to throw towards you. \nWhat will you do?")
        print([1],": Attack")
        print([2],": Block")
        print([3],": Dodge")
        print([4],": Run")
        choice = int(input()) #fighting wizard actions
        if choice == 1: #attack
            print("\n\nYou swing at the fire ball. The fireball hits you killing " \
            "you instantly. \n You Died.")
            text = input("Restart from Checkpoint? Y/N: ").upper()
            if text == "N":
                save = 0
            if text == "Y":
                save += 0
        elif choice == 2: #block
            print("\n\nYou duck down hiding behind your shield and barely survive the blast.")
            save += 1
        elif choice == 3:
            print("\n\nYou jump to the side narrowly avoiding the impact of the fireball.")
            save += 1
        elif choice == 4: #run
            print("\n\nYou turn your back on the wizard and run. While you do, he turns " \
            "you into plant. \n You Died")
            save = restart_check()
        else:
            print("Invalid input please type a whole number of 1-4.")
            save = 12
#+-----------------------------------------------------------------------------+
    if save == 13: #Final Chapter p.3 (Defeat the Wizard)
        print("The wizard drops to the ground his book of spells lands at your feet. "\
              "He begs and pleads for his life. \n\nWhat will you do?")
        print([1],": Spare the Wizard")
        print([2],": Execute the Wizard")
        print([3], "Become the New Wizard")
        choice = int(input()) #Choose your ending
        if choice == 1: #Spare and steal Grimoire
            print("\n\nYou spare the wizard but take his Grimoire and use it to rebuild" \
                "  your destroyed home. \nThe lands become peaceful once again and" \
                "  you are regarded as a hero!")
            save += 1
        elif choice == 2: #Execute Wizard
            print("\n\nYou take the wizards Grimoire. He thinks you will spare him, he " \
            "soon realizes what you intend to do and tries to run before you turn him" \
            " into broom. \n You saved the lands and are regarded a hero.")
            save += 1
        elif choice == 3: # steal the Grimoire
            print("\n\nYou steal the wizards Grimoire, and use it to turn the defeated" \
            " man to stone. From then on you reap havoc across the lands until you are" \
            " taken down just the same as the previous wizard. \n\n\n(Bad Ending)")
            save += 1
        else:
            print("Invalid input please type a whole number of 1-3.")
            save = 13
#+-----------------------------------------------------------------------------+
    if save == 14: #Epilogue
        print("\n\n\n\n\n\n Would you like to restart from the beginning?Y/N:")
        text = input().upper()
        if text == "N":
            print("Choose Chapter's 1-13")
            save_choice = int(input(range(1,13)))
            save = save_choice
        elif text == "Y":
            save = 0
        else:
            print("Invalid input. Try again.")
            save = 14
#+----------------------------------------------------------------------------+
