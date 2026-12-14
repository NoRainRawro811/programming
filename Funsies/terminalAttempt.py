# UNFINISHED 
from time import sleep as wait
import random
import time
from random import randint, uniform
from functioning.functionsToCall import type_print as tprint, human_type_print as hprint, cutline, line, boxlinet, boxlineb, load, waiting, dotting 
import platform
from platform import system, version 
import getpass
import sys
from pathlib import Path
import Funsies.magic8Ball as magic8Ball
import os
import shutil
from datetime import datetime
# The fxcking mother of all imports ^^^
Tools = Path(__file__).resolve().parents[1] / "Tools"
sys.path.append(str(Tools))
import checkingMyGradeStuff # type: ignore
#^^^ Importing somehting from Tools via a parent directory trick I found

print("\033[H\033[J", end="") # Clears the screen before anything else is printed 
COMPANY_NAME = "Outcasts Corporation"

# Functions for commands 
def help():
    print("\nAvailible commands are:\n")
    print("clear/cls - clears terminal.")
    print("help - displays help menu/page.")
    print("print [INPUT] - text entered is printed in the terminal.")
    print("m8ball - a magic 8 ball function in the terminal.")
    print("gradecheck - a multiple-level grade checking function in the terminal.")
    print("status - gives your system's statistics.")
    print("")
def clear():
    print("\033[H\033[J", end="")
def printf():
    parts = rawInput.split(maxsplit=1)
    cprint = parts[1] if len(parts) > 1 else ""
    print(f"\n{cprint}\n")
def m8ball():
    magic8Ball.main()
def gradecheck():
    checkingMyGradeStuff.main()
def status():
    # Getting the disk space in Gigabytes (1024**3 bytes)
    total, used, free = shutil.disk_usage("/")
    free_gb = free // (1024**3)
    total_gb = total // (1024**3)

    # The current time formmated well VVV
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 72)
    print(f"    {COMPANY_NAME.upper()} - SYSTEM DIAGNOSTICS")
    print("=" * 72)
    print(f"    User:           {getpass.getuser()}")
    print(f"    Node Name:      {platform.node()}")
    print(f"    OS:             {platform.system()} {platform.release()}")
    print(f"    Architecture:   {platform.machine()}")
    print(f"    Storage:        {free_gb} GB free / {total_gb} GB total")
    print(f"    Directory:      {os.getcwd()}")
    print(f"    System Time:    {now}")
    print("=" * 72)
# End of command functions 

# Dictionary of commands
commands = {
    "help": help,
    "clear": clear,
    "cls": clear,
    "print": printf,
    "m8ball": m8ball,
    "gradecheck": gradecheck,
    "status": status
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


