first_direction = input("Would you like to turn left or right? ")
if first_direction == "left":
    print("You have entered a haunted house")
    print(" you hear sounds. You see a hallway. and there are stairs")
    print("pick which to follow: \n a for follow the sounds \n b for down the hallway \n c for up the stairs")
    x = input("Enter your choice: ")
    if x == "a":
        print("You follow the sounds. You find a spring do you (a) inspect it or(b) look at the cabin with the steak sizziling")
        x = input("Enter your choice: ")
        if x == "a":
            print("You inspect it and and your reflection encapusates you to fall and you drown ")
        if x == "b":
            print(" You go into the cabin and the people there invite you in to hang out. You enjoy the cabin, find your future spouse and live happily ever after. No ferraris for lucious coats, but you have your friends and the cabin and that is good.")

    elif x == "b":
        print("You follow the hallway. and find a can do you (a) open it or (b) not")
        x = input("Enter your choice: ")
        if x == "a":
            print("you are safe and move onto the broken window. Do you destroy the window and escape the hallway (a) or not(b)")
            x = input("Enter your choice: ")
            if x == "b":
                print("poisin gas escaped and killed you")
            elif x == "a":
                print("you escape and are running. Do you (a) go steal a car or walk to a diner(b)")
                x = input("Enter your choice: ")
                if x == "a":
                    print("The car you steal blows up and you die")
                elif x == "b":
                    print("You eat food and the diner pays for your meal. Do (a)you thank them or (b) ditch.")
                    x = input("Enter your choice: ")
                    if x == "a":
                        print("The diner gives you a job and protection. Do you(a) accept the job or (b)not")
                        x = input("Enter your choice: ")
                        if x == "a":
                            print("You earn a stable salary and are able to live a regular life")
                        if x == "b":
                            print("someone mistakes you for a relative they wanted to kill like in the case of Mike Evans and you get shot and die.")
                    elif x == "b":
                        print("You trip and fall on your way out and pass away from a stroke.")
        elif x == "b":
            print("A robber holds you up and kills you in the hallway")

    elif x == "c":
        print("You go up the stairs.")
        print("You have gone up the stairs and you see a dragon. You have to fight it. You have a sword and a shield. Do you want to use a, the sword or b the shield?")
        x = input("Enter your choice: ")
        if x == "a":
            print("You have killed the dragon, but there are poisin mice still on the ground. Do you want to a, fight the mice or b, instant death?")
            x = input("Enter your choice: ")
            if x == "a":
                print("You have fought the mice and move on to the next obstacle. You see a door. Do you want to a, go in the door or b, stay in the room and die?")
            if x == "b":
                print("You have chosen instant death. You have died. Game over.")
else:
    print("You have chosen to go right. You see a waterfall. Do you want to a go in the waterfall or b, look at its beauty?")
    x = input("Enter your choice: ")
    if x == "a":
        print("There is a hidden cave behind the water fall. You have found diamonds, rubys, saphires, and gold. You have also found a hidden map with directions to your mansion. Do you a go there or choose b and die")
        x = input("Enter your choice: ")
        if x == "a":
            print("You have chosen to go to your mansion. You have found your way home and you are safe.  Choose a to be comfortable with what you have and live the rest of your live. Choose b and search for more treasure so you can by a ferrari and a rolls royce for your wife.")
            x = input("Enter your choice: ")
            if x == "a":
                print("You have chosen to be comfortable with what you have and live the rest of your life. You are happy and safe. Game over.")
            elif x == "b":
                print("You have chosen to search for more treasure. You have found a hidden cave with a dragon. You have to fight it. You have a gun and a rocketlauncher. Do you want to use a, the sword or b the shield?")
                x = input("Enter your choice: ")
                if x == "a":
                    print("You have shot the dragon and it has died. You get the ferrari and the rolls royce for your wife. You are happy and safe. Do you want more treasure and get everything you ever wanted? or b be satisfied with what you have and stop playing?")
                    x = input("Enter your choice: ")
                    if x == "a":
                        print("You have gone into a room where there is the most beautiful woman, more beautiful than Pandora. Do you a, have sex with her or b, stay locked in a room with her and refuse all sexual activity even though she is asking you non stop for some.")
                        x = input("Enter your choice: ")
                        if x == "a":
                            print("Congratulations, you have had sex with a woman more beautiful than pandora, you have lost your wife and everything you have. You have lost everything and die a miserable man. If you refused all temptation, you have remained faithful and won everything you could ever want in life. Most importantly you with winning or not have realized Jesus loves you")
                        if x == "b":
                            print("You have lost everything and die a miserable man. If you refused all temptation, you have remained faithful and won everything you could ever want in life. Most importantly you with winning or not have realized Jesus loves you, because he is more than part of everything you could ever want and is more fufilling than material things. You have won!")
        elif x == "b":
            print("A mountain lion attacked you. You bleed out and die. Game over.")
    elif x == "b":
        print("You have died looking at the splendor,game over")