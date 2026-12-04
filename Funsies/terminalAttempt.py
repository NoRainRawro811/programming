from time import sleep as wait
import random
import time
from random import randint, uniform
from functioning.functionsToCall import type_print as tprint, human_type_print as hprint, cutline, line, boxlinet, boxlineb, load, waiting, dotting 
import platform
from platform import system, version 
import getpass
# The fxcking mother of all imports ^^^

print("\033[H\033[J", end="") # Clears the screen before anything else is printed 

COMPANY_NAME = "Outcasts Corporation"

# Functions for commands 
def help():
    print("\nAvailible commands are:\n")
    print("clear - clears terminal.")
    print("help - displays help menu/page.")
    print("print [INPUT] - text entered is printed in the terminal.")
def clear():
    print("\033[H\033[J", end="")
def printf():
    parts = rawInput.split(maxsplit=1)
    cprint = parts[1] if len(parts) > 1 else ""
    print(f"\n{cprint}\n")
# End of command functions 

# Dictionary of commands
commands = {
    "help": help,
    "clear": clear,
    "print": printf
}

print(f"Computer {system()} [Version {version()}]") # For accurate information 
print(f"(c){COMPANY_NAME}. All rights reserved.\n") # Terminal name immitation of Windows' reservation 

# Input area VVV
while True:
    rawInput = input(f"{getpass.getuser()}@{system()}:~$ ") # Real information as well as a Linux-style terminal look 

    if not rawInput: # Allows blank inputs to not cause errors 
        continue

    command = rawInput.split()[0].lower() # takes only the first word of whatever was entered and make that the command.
 #                                    # Note: this unintentionally means that all commands must be one word. Otherwise, that's a later problem. 
    
    # If and elif statements that basically check if whatever the user put actually works. 
    if command in commands:
        commands[command]()
    elif command == "exit":
        break
    elif command not in commands:
        print(f"'{command}' is not recognized as a valid command.\n")


