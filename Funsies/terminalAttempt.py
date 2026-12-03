from time import sleep as wait
import random
import time
from random import randint, uniform
from functioning.functionsToCall import type_print as tprint, human_type_print as hprint, cutline, line, boxlinet, boxlineb, load, waiting 
import platform
from platform import system, version 
import getpass

print("\033[H\033[J", end="")

COMPANY_NAME = "Outcasts Corporation"

def help():
    print("\nThis is help text.\n")
def clear():
    print("\033[H\033[J", end="")


commands = {
    "help": help,
    "clear": clear
}

print(f"Computer {system()} [Version {version()}]")
print(f"(c){COMPANY_NAME}. All rights reserved.\n")

while True:
    command = input(f"{getpass.getuser()}@{system()}:~$ ")

    if command in commands:
        commands[command]()
    elif command == "exit":
        break


