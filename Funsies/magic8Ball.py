# FINISHED 
import time 
import random 
# Dictionary with answers VVV
answers = [
  "It is certain.", # Affirmative 1 
  "It is decidedly so.", # Affirmative 2 
  "Without a doubt.", # Affirmative 3
  "Yes, definitely.", # Affirmative 4
  "You may rely on it.", # Affirmative 5
  "As I see it, yes.", # Affirmative 6
  "Most likely.", # Affirmative 7
  "Outlook good.", # Affirmative 8
  "Yes.", # Affirmative 9 
  "Signs point to yes.", # Affirmative 10
  "Reply hazy, try again.", # Non-committal 1 
  "Ask again later", # Non-committal 2
  "Better not tell you now.", # Non-committal 3
  "Cannot predict now.", # Non-committal 4
  "Concentrate and ask again.", # Non-committal 5
  "Don't count on it.", # Negative 1
  "My reply is no.", # Negative 2
  "My sources say no.", # Negative 3
  "Outlook not so good.", # Negative 4
  "Very doubtful." # Negative 5 
  ]
# Used to immitate time shaking/loading VVV
def waiting():
   time.sleep(random.uniform(0.05, 0.6))
def shake():
    for times in range(random.randint(1,3)):
        for dots in ["   ", ".  ", ".. ", "..."]:
            print(f"\rShaking{dots}", end="", flush=True)
            waiting()
    print("\rShaking...Done!\n")
# Shakes 8 ball multiple times.
def morem8ball():
    times = int(input("\nHow many times do you want to shake the Magic 8 Ball? "))
    shake()
    print("Results:\n")
    for i in range(times):
        m8ballmore()
        i = i + 1

def learn():
    print("\nThe Magic 8 Ball isn't actually empty") 
    print("but has a die with 20 sides, and depending on the ") 
    print("number rolled, the appropriate response appears on ") 
    print("that little screen on it.\n") 
# 8 Ball code
def m8ballmore():
    print(random.choice(answers))
def m8ball():
    shake()
    print(random.choice(answers))
# Formatting vvv
def line():
    print("-" * 20)
# Runs everything vvv
def main():
   line()
   print("Magic 8 Ball!")
   line()
   while True:
      print("\nWhat would you like to do?")
      print("1. Shake Magic 8 ball.")
      print("2. Shake Magic 8 ball (multiple times)")
      print("3. Learn how Magic 8 Balls work")
      print("You can enter 'q' to end the program in this menu.")
      choice = input("Enter the number only: ").strip().lower()
      if choice == "1":
          m8ball()
          input("\nEnter to continue: ")
          continue
      elif choice == "2":
          morem8ball()
          input("\nEnter to continue: ")
          continue
      elif choice == "3":
          learn()
          input("\nEnter to continue: ")
          continue
      elif choice == "q":
          break
      elif choice == None:
          break
      else:
          print("\nType the number for the selection.")

if __name__ == "__main__":
    main()