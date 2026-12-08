# UNFINISHED
from functioning.functionsToCall import type_print as tprint, human_type_print as hprint, cutline, line, boxlinet, boxlineb, load, waiting, dotting, loadAlt, decidots, loadLength
from time import sleep as wait
import random
import time
from random import randint, uniform
from platform import system, version 
import platform


node = "[" + platform.node() + "]" 
ser = "[SCRAPER]"

def start():
    decidots(a=1,b=3,c=f"{node} Establishing connection to NET")
    decidots(a=0.1,b=2,c=f"{node} Active VPN check")
    decidots(a=1,b=2,c=f"{node} Spoofing location")
    decidots(a=1,b=1,c=f"{node} Connecting to external server")
    print(f"{ser} Downloading interface")
    loadAlt(f="#",e="-")
    print(f"{ser} Downloading commands")
    loadAlt(f="#",e="-")
    print(f"{ser} Downloading Developer commands")
    print(f"[ERR] No developer priveleges!")
    decidots(a=1,b=3,c=f"[AUTOFIX] Finding password")







def main():
    start()


if __name__ == "__main__":
    main()