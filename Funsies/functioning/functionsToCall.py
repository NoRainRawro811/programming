import time
import random

# TIME/RANDOM NEEDED FOR THIS ONE VVV 
def type_print(text, delay=(0.02)):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(end="", flush=True) 
#Alt:
def human_type_print(text, delay=None):
    for char in text:
        print(char, end="", flush=True)
        current_delay = delay if delay is not None else random.uniform(0.01, 0.1)
        time.sleep(current_delay)
    print(end="", flush=True) 


def error():
    print("If you're reading this, one of us messed something up.")


def cutline():
   print("\r                                                     ")


def load():
    progress = 0
    barLength = 20
    filledCount = int((progress / 100) * barLength)
    filled = "\u2588" * barLength # makes █
    empty = "\u2591" * (barLength - filledCount) # makes ░
    while progress < 100:
       progress += random.randint(1, 12)
       if progress > 100:
          progress = 100
       filledCount = int((progress / 100) * barLength)
       filled = "█" * filledCount
       empty = "░" * (barLength - filledCount)
       print(f"\rLoading: [{filled}{empty}] {progress}%", end="", flush=True)
       time.sleep(random.uniform(0.05, 0.6))
    print("\nLoading: Done!")

def loadAlt(f,e):
    progress = 0
    barLength = 20
    filledCount = int((progress / 100) * barLength)
    filled = f"{f}" * barLength # makes █
    empty = f"{e}" * (barLength - filledCount) # makes ░
    while progress < 100:
       progress += random.randint(1, 12)
       if progress > 100:
          progress = 100
       filledCount = int((progress / 100) * barLength)
       filled = f"{f}" * filledCount
       empty = f"{e}" * (barLength - filledCount)
       print(f"\rLoading: [{filled}{empty}] {progress}%", end="", flush=True)
       time.sleep(random.uniform(0.05, 0.6))
    print("\nLoading: Done!")

def loadLength(f,e,ti,tii):
    progress = 0
    barLength = 20
    filledCount = int((progress / 100) * barLength)
    filled = f"{f}" * barLength # makes █
    empty = f"{e}" * (barLength - filledCount) # makes ░
    while progress < 100:
       progress += random.randint(1, 12)
       if progress > 100:
          progress = 100
       filledCount = int((progress / 100) * barLength)
       filled = f"{f}" * filledCount
       empty = f"{e}" * (barLength - filledCount)
       print(f"\rLoading: [{filled}{empty}] {progress}%", end="", flush=True)
       time.sleep(random.uniform(ti, tii))
    print("\nLoading: Done!")


def dotting(a,b,c):
   for times in range(random.uniform(a,b)):
       for dots in ["   ", ".  ", ".. ", "..."]:
           print(f"\r{c}{dots}", end="", flush=True) 
           waiting()
   print(f"\r{c}...Done!\n", end="", flush=True) 

# Gemini fxckxss code VVV
def decidots(a, b, c):
  # Calculate a future timestamp using your float range
  end_time = time.time() + random.uniform(a, b)

  while time.time() < end_time:
    for dots in ["   ", ".  ", ".. ", "..."]:
      print(f"\r{c}{dots}", end="", flush=True)
      waiting()
      # Optional: stop mid-cycle as soon as the exact float time runs out
      if time.time() >= end_time:
        break

  print(f"\r{c}...Done!\n", end="", flush=True)
# Gemini fxckxss code ^^^


def line():
   print("-" * 35)

def boxlinet():
   print("┏", "━" * 35, "┓")
def boxlineb():
   print("┗", "━" * 35, "┛")

# Needs TIME and RANDOM VVV
def waiting():
   time.sleep(random.uniform(0.05, 0.6))

def clear():
    print("\033[H\033[J", end="")

