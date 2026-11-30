from time import sleep as wait

def type_print(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        wait(delay)
    print()  # Moves to the next line after finishing

type_print("This needs to be tested right fucking now.")
type_print("Please work, I don't understand.")