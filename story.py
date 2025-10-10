def intro():
    print("You wake up in a dark forest. You can go left or right.")
    choice = input("Which direction do you choose? (left/right/center): ").strip().lower()
    if choice == "left":
        left_path()
    elif choice == "right":
        right_path()
    elif choice == "center":
        center_path()    
    else:
        print("You stand still, unsure what to do. The forest swallows you.")

def left_path():
    print("You walk left and find a mysterious glowing sword stuck in a stone.")
    print("You have the power to control light, fly and shoot laser's and have a laser sword.") 


def right_path():
    print("You walk right and encounter a talking squirrel who challenges you to a duel.")
    print("You have the ability to control time, summon and control black holes and absorb light ")
    print("One day you were out in the forrest playing fetch with your pet minotaur, you launched the ball miles away and your pet went to retrieve it. You've waited for hours for him to come back to find him decapitated.")
    print("You see the one responsible flying away with a laser sword. On that day you vowed to take revenge on who you later find out to be the light hero.")

def center_path():
   print("You choose neither you are now a powerless slug!")

              

if __name__ == "__main__":
    intro()  


