" Requirements "
# The game must has more than six rooms
# Each room should own it's function
# The user can move freely between connected rooms
# It has a puzzle the player must solve
# It uses an inventory system
# And everything is printed in the console with no graphics.

import sys

# ANSI color codes for console text coloring. These are optional and may
# not display on all terminals (especially on Windows without ANSI support).
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Global game state
# `inventory` stores item names collected by the player (like key, coin).
# `current_room` keeps track of which room function should be active next.
inventory = []
current_room = "entrance"


# -------------------- Helper functions --------------------

# Pause the game until the player presses ENTER.
def pause():
    """
    Used at the start to give the player a time before the game begins.
    """
    input("\nPress ENTER to continue...")


def print_header(text):
    print("\n" + CYAN + "=" * 50)
    print(text)
    print("=" * 50 + RESET)


# -------------------- Room functions --------------------
# Each room is implemented as a function. They loop until the player, chooses to move to a connected room


# Entrance Hall: Where the game start
def entrance():
    global current_room

    print_header("Entrance Hall")
    print("You stand inside the entrance of an old abandoned mansion.")
    print("There are doors to the NORTH and EAST.")
    print("A dusty key lies on the floor.")

    while True:
        # Show available commands for clarity
        print("\nOptions: look | take key | north | east | inventory")
        choice = input("> ").lower()

        # if user type 'look' to get a short description
        if choice == "look":
            print("The hall is quiet... too quiet. That key might be useful.")

        # if user type 'take key' to pick up a key (adds 'key' to inventory)
        elif choice == "take key":
            # Add the key to inventory only if not already present
            if "key" not in inventory:
                inventory.append("key")
                print(GREEN + "You picked up the key." + RESET)
            else:
                print("You already took it.")

        # 'north' to go to the library
        elif choice == "north":
            # Move to library by changing the shared `current_room` state
            current_room = "library"
            return
        
        # 'east' to go to the kitchen
        elif choice == "east":
            # Move to kitchen
            current_room = "kitchen"
            return
        
        # inventory: to show current inventory
        elif choice == "inventory":
            print("Inventory:", inventory)

# Library: contains a locked chest that requires the key.
def library():
    global current_room
    print_header("Library")
    print("Tall shelves filled with dusty books surround you.")
    print("There is a LOCKED chest in the corner.")
    print("Doors lead SOUTH and EAST.")

    while True:
        print("\nOptions: look | open chest | east | south | inventory")
        choice = input("> ").lower()

        # if user type 'look' to get a short description
        if choice == "look":
            print("Books... books everywhere. The chest looks important.")

        # open chest: attempts to open the chest; requires 'key' in inventory.
        elif choice == "open chest":
            # If player has the key, reward them with a coin
            if "key" in inventory:
                print(GREEN + "You unlocked the chest and found a golden coin!" + RESET)
                if "coin" not in inventory:
                    inventory.append("coin")
            else:
                print(RED + "The chest is locked. You need a key." + RESET)
        
        # east: goes to the hallway
        elif choice == "east":
            current_room = "hallway"
            return
        
        # south: returns to the entrance
        elif choice == "south":
            current_room = "entrance"
            return
        
        # inventory: to show current inventory
        elif choice == "inventory":
            print("Inventory:", inventory)


# Kitchen: connects back to entrance and to the dining room.
def kitchen():
    """
    This room doesn't contain items in the current design but provides
    a route to the puzzle area (dining room).
    """
    global current_room
    print_header("Kitchen")
    print("Rusty pots and pans hang from the ceiling.")
    print("There is a strange smell. Doors lead WEST and NORTH.")

    while True:
        print("\nOptions: look | north | west | inventory")
        choice = input("> ").lower()

        # if user type 'look' to get a short description
        if choice == "look":
            print("Something feels off... but you find nothing useful.")

        # north: goes to dining room
        elif choice == "north":
            # Move to dining room where the coin is used
            current_room = "dining_room"
            return
        
        # west: goes to enterance
        elif choice == "west":
            # Go back to entrance
            current_room = "entrance"
            return
        
        # inventory: to show current inventory
        elif choice == "inventory":
            print("Inventory:", inventory)


# Dining Room: puzzle room.
def dining_room():
    """
    The door to the north is locked and requires the golden coin to unlock.
    The player must find the coin (in the library chest) and then 'use coin'
    here to reach the treasure room.
    """
    global current_room
    print_header("Dining Room")
    print("A long wooden table sits in the center.")
    print("There is a DOOR with a golden slot. It leads NORTH, but the door is locked.")
    print("You can go SOUTH or try to unlock the door.")

    while True:
        print("\nOptions: look | use coin | south | north | inventory")
        choice = input("> ").lower()

        # if user type 'look' to get a short description
        if choice == "look":
            print("The golden slot is shaped exactly like a coin...")

        elif choice == "use coin":
            # Insert coin to open the special door (puzzle solution)
            if "coin" in inventory:
                print(GREEN + "You insert the golden coin. The door unlocks!" + RESET)
                current_room = "treasure_room"
                return
            else:
                print(RED + "You do not have the coin." + RESET)

        elif choice == "north":
            # Trying to force the door without the coin fails
            print(RED + "The door is locked!" + RESET)
        
        # south: goes kitchen
        elif choice == "south":
            current_room = "kitchen"
            return
        
        # inventory: to show current inventory
        elif choice == "inventory":
            print("Inventory:", inventory)


# Hallway: connects library and attic (corridor).
def hallway():
    """
    A simple connector room with a hint-like description.
    """
    global current_room
    print_header("Hallway")
    print("A dark corridor stretches ahead. Doors lead WEST and NORTH.")

    while True:
        print("\nOptions: look | north | west | inventory")
        choice = input("> ").lower()

        # if user type 'look' to get a short description
        if choice == "look":
            print("The hallway feels cold. A draft comes from the north.")

        # north: goes Attic
        elif choice == "north":
            current_room = "attic"
            return
        
        # west: goes Library
        elif choice == "west":
            current_room = "library"
            return
        
        # inventory: to show current inventory
        elif choice == "inventory":
            print("Inventory:", inventory)


# Attic: dead-end room (only leads back south to hallway).
def attic():
    """
    Currently contains no items, but can be extended with clues.
    """
    global current_room
    print_header("Attic")
    print("Dust fills the air. You hear faint creaking sounds.")
    print("There is nothing here but old boxes.")
    print("You can only go SOUTH.")

    while True:
        print("\nOptions: look | south | inventory")
        choice = input("> ").lower()

        # if user type 'look' to get a short description
        if choice == "look":
            print("Just boxes. Nothing useful.")
        
        # south: Hallway
        elif choice == "south":
            current_room = "hallway"
            return
        
        # inventory: to show current inventory
        elif choice == "inventory":
            print("Inventory:", inventory)

# Treasure Room: end of the game.
def treasure_room():
    """
    When this function runs the player has solved the puzzle and the program
    exits with a congratulatory message.
    """
    global current_room
    print_header("Treasure Room")
    print(GREEN + "You found the hidden treasure! Congratulations!" + RESET)
    print("Your adventure is complete.\n")
    sys.exit()


# -------------------- Main game loop --------------------


def main():
    print_header("Welcome to the Mansion Adventure!")
    pause()

    # Main loop: repeatedly call the function corresponding to the
    # current room. Each room function updates `current_room` when the
    # player moves to another room.
    while True:
        if current_room == "entrance":
            entrance()
        elif current_room == "library":
            library()
        elif current_room == "kitchen":
            kitchen()
        elif current_room == "dining_room":
            dining_room()
        elif current_room == "hallway":
            hallway()
        elif current_room == "attic":
            attic()
        elif current_room == "treasure_room":
            treasure_room()


# Start the game when the module is executed directly
if __name__ == "__main__":
    main()
