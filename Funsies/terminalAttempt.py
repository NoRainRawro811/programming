from time import sleep as wait
import random
import time
from random import randint, uniform
from functioning.functionsToCall import type_print as tprint, human_type_print as hprint, cutline, line, boxlinet, boxlineb, load 
import platform
from platform import system, version 

COMPANY_NAME = "Outcasts Corporation"

print(f"Computer {system()} [Version {version()}]")
print(f"(c){COMPANY_NAME}. All rights reserved.\n")

while True:
    command = input(f"{platform.uname()}@{system()}:~$ \n")
