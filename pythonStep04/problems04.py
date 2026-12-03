# Name: Aurora Tackett
# Date: 
# Program: 
# Description: Every task neatly made into one coherent selectable and repeatable program. 
import time
def type_print(text, delay=(0.02)):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(end="", flush=True) 

def error():
    print("If you're seeing this error text, one of us messed something up.")

def task1():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description:  counting to 10 for loop
    for i in range(1, 11):
        print(i)
        i = i + 1


def task2():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Count to 10 while loop
    i = 1
    while i < 11:
        print(i)
        i = i + 1



def task3():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Even nums
    for i in range(2, 22, 2):
        print(i)
        i = i + 1


def task4():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Add 1 to 100 
    total = 0
    for number in range(1, 101):
        total = total + number
    print(total)



def task5():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Password checker
    PASSWORD = "python123"
    while True:
        guess = input("Enter the password: ")
        if guess == PASSWORD:
            print("Access granted!")
            break
        elif guess == "exit":
            break
        else:
            print("Try again!")
            continue


def task6():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Times table
    num = int(input("Enter a number: "))
    for i in range(1, 11):
        print(num * i)
        i = i + 1


def task7():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Add numbers until zero
    number = int(input("Enter a number (0 to stop): "))
    total = 0
    while number != 0:
        total = total + number
        number = int(input("Enter a number (0 to stop): "))
    type_print(f"The sum is {total}")


def task8():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Countdown 
    print("Count down from: 5")
    for i in range(1,6):
        print(i)
        i = i - 1
    type_print("Liftoff!")


def task9():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Pos or neg
    number = int(input("Enter a number (0 to stop): "))
    while number != 0:
        if number > 0:
            print("Positive")
        elif number < 0:
            print("Negative")
    type_print("All done.")


def task10():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: Average of five test scores 
    total = 0
    for scores in range(5):
        scores = int(input("Test score: "))
        total = total + scores
    average = total / 5
    print(f"Average: {average:.2f}")


def task11():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: rating thingamajig
    rating = int(input("Rate the python file (1-10): "))
    while rating < 1 or rating > 10:
        print("Please enter a whole number at or between 1 and 10.")
        rating = int(input("Rate the python file (1-10): "))
    print(f"Your rating: {rating}")


def task12():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: star bar
    name = input("Player name: ")
    points = int(input("Points scored: "))
    bar = ""
    for count in  range(points):
        bar = bar + "*"
    print(f"{name}: {bar}")


def task13():
    # Name: Aurora Tackett
    # Date: 12/2/26
    # Program: problems04.py
    # Description: count but different
    number = int(input("Enter a number (0 to stop): "))
    total = 0
    count = 0
    while number != 0:
        total = total + number
        count = count + 1
        number = int(input("Enter a number (0 to stop): "))
    type_print(f"You entered {count} numbers.")
    type_print(f"The sum is {total}")



def main():
    while True:
        print("Which problem would you like?")
        print("1. Problem 1")
        print("2. Problem 2")
        print("3. Problem 3")
        print("4. Problem 4")
        print("5. Problem 5")
        print("6. Problem 6")
        print("7. Problem 7")
        print("8. Problem 8")
        print("9. Problem 9")
        print("10. Problem 10")
        print("11. Problem 11")
        print("12. Problem 12")
        print("13. Problem 13")
        print("Enter \"q\" to quit.")
        choice = input("Please type only the number: ")
        if choice == "1":
            task1()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "2":
            task2()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "3":
            task3()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "4":
            task4()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "5":
            task5()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "6":
            task6()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "7":
            task7()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "8":
            task8()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "9":
            task9()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "10":
            task10()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "11":
            task11()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "12":
            task12()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice == "13":
            task13()
            input("\nPress 'Enter' to continue to menu.")
            continue
        elif choice.lower() == "q":
            break
        else:
            type_print("Please type 1 for task A, 2 for task B, or 3 for task C.")
            time.sleep(2)
            continue


main()