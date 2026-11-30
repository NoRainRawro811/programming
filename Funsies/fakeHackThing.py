from time import sleep as wait
import random
import time
from random import randint, uniform

ALS = "Active Learning Superintelligence"
DAFFIE = "Desktop Assistant for Frugal Intel-based Efforts"
CLAIWA = "Conscious Learning Artificial Intelligence with Awareness"
HAIWCA = "Humanlike Artificial Intelligence with Chatting Ability"
AHMIT = "Artificial Human Mind in Terminal"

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

def ALS():
   pass
def DAfFIE():
   pass
def CLAIwA():
   pass
def HAIwCA():
   pass


def bootahmit():
   print(f"[START] Booting {AHMIT} with base-level access")

def AHMiT():
   while True:
      choice = input(f"Are you sure you would like to boot {AHMIT}? (y/n): ").strip().lower()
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
         break
      elif ai == "als":
         ALS()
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