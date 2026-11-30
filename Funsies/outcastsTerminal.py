from time import sleep as wait
import random
import time
from random import randint, uniform
from aiTest import run

ALS = "Active Learning Superintelligence"
DAFFIE = "Desktop Assistant for Frugal Intel-based Efforts"
CLAIWA = "Conscious Learning Artificial Intelligence with Awareness"
HAIWCA = "Humanlike Artificial Intelligence with Chatting Ability"
AHMIT = "Artificial Human Mind in Terminal"

def type_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        wait(delay)
    print(end="", flush=True) 

def cutline():
   print("                                                     ")

def line():
   print("-" * 35)

def load():
    progress = 0
    barLength = 20
    filledCount = int((progress / 100) * barLength)
    filled = "\u2588" * barLength # makes █
    empty = "\u2591" * (barLength - filledCount) # makes ░
    while progress < 100:
       progress += randint(1, 12)
       if progress > 100:
          progress = 100
       filledCount = int((progress / 100) * barLength)
       filled = "█" * filledCount
       empty = "░" * (barLength - filledCount)
       print(f"\rLoading: [{filled}{empty}] {progress}%", end="", flush=True)
       wait(uniform(0.05, 0.6))
    print("\nLoading: Done!")

def help():
   print("There are several different AI that Outcasts Co. specializes in.")
   print("This includes:")
   print(f"ALS - {ALS}")
   print(f"DAfFIE - {DAFFIE}")
   print(f"CLAIwA - {CLAIWA}")
   print(f"HAIwCA - {HAIWCA}")
   print(f"AHMiT - {AHMIT}")

def hold(sys,ver):
   pass

def boot():
   pass

def als():
   pass
def DAfFIE():
   pass
def CLAIwA():
   pass
def HAIwCA():
   pass

status = "OK            "
miss = "MISSING         "
nFound = "NOT FOUND     "
device = "NO SUCH DEVICE"
und = "UNDEFINED        "
perm = "PERMITTED       "
den = "DENIED           "
asden = "ACCESS DENIED  "
nrec = "NOT RECOGNIZED  "
def waiting():
   wait(uniform(0.05, 0.6))

#def hold(sys, ver):
#   for times in range(randint(1, 3)):
#      for dots in ["   ", ".  ", ".. ", "..."]:
#            print(f"\r[{ver}] {sys}     {dots}", end="", flush=True)
#            waiting()



def bootahmit():
   ver = "BOOT"
   print("Establishing connections to AHMiT server via API")
   load()
   for times in range(randint(1,3)):
      for dots in ["   ", ".  ", ".. ", "..."]:
         print(f"\r[{ver}] Booting {AHMIT} with base-level access  {dots}", end="", flush=True)
         waiting()
   print(f"\r[{ver}] Booting {AHMIT} with base-level access        {status}\n")
   run()

def AHMiT():
   while True:
      choice = input(f"\nAre you sure you would like to boot {AHMIT}? (y/n): ").strip().lower()
      if choice == "y":
         bootahmit()
         break
      elif choice == "n":
         break
      else: 
         break

def main():
   line()
   print("WELCOME TO OUTCASTS-TERMINAL")
   line()
   print("2024 Outcasts Company. All rights reserved.")
   while True:
      print("Enter 'h' for the help menu.\nEnter 'q' to exit the program.")
      ai = input("Which AI needs to boot? ").strip().lower()
      if ai == "q":
         break
      elif ai == "h":
         help()
         continue
      elif ai == "als":
         als()
         break
      elif ai == "daffie":
         DAfFIE()
         break
      elif ai == "claiwa":
         CLAIwA()
         break
      elif ai == "haiwca":
         HAIwCA()
         break
      elif ai == "ahmit":
         AHMiT()
         break
      else:
         print("Enter a valid input.")
         continue




main()