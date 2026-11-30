import time

# TIME NEEDED FOR THIS ONE VVV 
def type_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(end="", flush=True) 


def error():
    print("If you're reading this, one of us messed something up.")


def cutline():
   print("\r                                                     ")