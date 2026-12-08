import time
import random

def type_print(text, delay=None):
    for char in text:
        print(char, end="", flush=True)
        current_delay = delay if delay is not None else random.uniform(0.01, 0.1)
        time.sleep(current_delay)
    print(end="", flush=True) 

type_print("This needs to be tested right friggin now.\n")
type_print("Please work, I don't understand.")