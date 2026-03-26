def main():
    while True:
        game_intro()
        play_again = input("Do you want to play again? Type 'yes' to restart or 'no' to exit: ").lower()
        if play_again != 'yes':
            print("Thank you for playing the Hero's adventure game! Goodbye!")
            break

def get_input(prompt, valid_choices=None):
    """
    Get user input and optionally validate against a list of valid choices.
    Returns the input in lowercase.
    """
    while True:
        user_input = input(prompt).strip().lower()
        if valid_choices is None or user_input in valid_choices:
            return user_input
        print(f"Invalid choice. Please choose {', '.join(valid_choices)}.")

def game_intro():
    """
    Display the game introduction, ask for the player's name, and start the adventure.
    """
    print("Welcome to the Hero's adventure game!")
    print("You are a brave hero on a quest to find the hidden treasure.")
    print("What is your name, brave hero?")
    player_name = input("Enter your name: ").strip()
    print(f"Welcome, {player_name}! Your adventure begins now.")
    print("You find yourself at a crossroads. Do you want to explore the forest or the cave?")
    choice = get_input("Type 'forest' to explore the forest or 'cave' to explore the cave: ", ['forest', 'cave'])
    if choice == 'forest':
        explore_forest(player_name)
    else:
        explore_cave(player_name)

def explore_forest(player_name):
    """
    Handle the forest path choices and outcomes.
    """
    print(f"{player_name}, you have chosen to explore the forest.")
    print("You see a river flowing nearby and a tall tree that you can climb.")
    choice = get_input("Do you want to follow the river or climb the tree? Type 'river' or 'tree': ", ['river', 'tree'])
    if choice == 'river':
        print("You follow the river and find a hidden waterfall with a secret cave behind it. You enter the cave and find the treasure! Congratulations!")
    else:
        print("You climb the tree and enjoy the beautiful view, but unfortunately, you don't find any treasure. Maybe try exploring the river next time!")

def explore_cave(player_name):
    """
    Handle the cave path choices and outcomes.
    """
    print(f"{player_name}, you have chosen to explore the cave.")
    print("The cave is dark and eerie. You can either light a torch or explore in the dark.")
    choice = get_input("Do you want to light a torch or explore in the dark? Type 'torch' or 'dark': ", ['torch', 'dark'])
    if choice == 'torch':
        print("You light the torch and find a hidden passage that leads you to the treasure! Congratulations!")
    else:
        print("You stumble in the dark and fall into a pit. Unfortunately, you don't find any treasure. Maybe try lighting a torch next time!")

def main():
    """
    Main game loop. Runs the adventure game and allows replaying or exiting.
    """
    while True:
        game_intro()
        play_again = get_input("Do you want to play again? Type 'yes' to restart or 'no' to exit: ", ['yes', 'no'])
        if play_again != 'yes':
            print("Thank you for playing the Hero's adventure game! Goodbye!")
            break

if __name__ == "__main__":
    main()

