import time

def type_print(text, delay=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()  # Moves to the next line after finishing

type_print("Hello, world! This looks like someone is typing.")
