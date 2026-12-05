

import time
import random

def slow_print(text, delay=0.05):
    """Print text slowly for dramatic effect."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def game_intro():
    slow_print("You wake up... cold, alone, and surrounded by darkness.")
    slow_print("The air is damp. Something is moving in the shadows...")
    slow_print("You must find a way out before it finds you.")

def choose_path():
    slow_print("\nTwo paths lie ahead:")
    slow_print("1. Follow the faint light.")
    slow_print("2. Walk deeper into the darkness.")
    choice = input("Choose (1 or 2): ")
    return choice

def light_path():
    slow_print("\nYou follow the light...")
    time.sleep(1)
    if random.choice([True, False]):
        slow_print("It's a lantern! You survive the night.")
    else:
        slow_print("The light was a trap. A shadow engulfs you.")
        slow_print("GAME OVER.")

def dark_path():
    slow_print("\nYou step deeper into the dark...")
    time.sleep(1)
    if random.choice([True, False]):
        slow_print("You find a hidden door and escape!")
    else:
        slow_print("The darkness whispers your name... forever.")
        slow_print("GAME OVER.")

def play_game():
    game_intro()
    choice = choose_path()
    if choice == "1":
        light_path()
    elif choice == "2":
        dark_path()
    else:
        slow_print("You hesitate... and the darkness takes you.")
        slow_print("GAME OVER.")

if __name__ == "__main__":
    play_game()


