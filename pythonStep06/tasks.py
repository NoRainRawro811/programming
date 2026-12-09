# Name: Aurora Tackett
# Date: 
# Program: 
# Description: Every task neatly made into one coherent selectable and repeatable program. 

def error():
    print("If you're seeing this error text, one of us messed something up.")

def task1():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Print a list
    foods = ["pizza", "tacos", "ramen", "wings"]
    for food in foods:
        print(f"{food}")


def task2():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: List of states
    states = ["Ohio", "Texas", "Maine", "Utah", "Iowa"]
    print(f"First: {states[0]}\nLast: {states[-1]}\nCount: {len(states)}")


def task3():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: change an item
    lists = ["milk", "bread", "eggs"]
    print(lists)
    lists[1] = "bagels"
    lists.append("juice")
    print(lists)


def task4():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: numbered menu
    snacks = ["Chips", "Pretzels", "Popcorn", "Trailmix"]
    print("--- Snack Menu ---")
    for i in range(len(snacks)):
        print(f"{i + 1}. {snacks[i]}")



def task5():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: list from input
    names = []
    one = input("Player name: ")
    names.append[one]
    two = input("Player name: ")
    names.append[two]
    three = input("Player name: ")
    names.append[three]
    print(f"Team: {one}, {two}, {three}")

def task6():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Total and average
    prices = [4.99, 12.50, 3.25, 8.00]
    total = 0 
    for time in prices:
        total = total + prices
    average = total / len(prices)
    print(f"Total: {total}\nAverage: {average:.1f}")

def task7():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Count the passing scores
    scores = [88, 64, 92, 71, 55, 79, 100]
    for i in range(len(scores)):
        if scores[i] >= 70:
            passing = passing + 1
    print(f"{passing} of {len(scores)} scores are passing.")


def task8():
    global temps
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Highest temp
    temps = [61, 58, 67, 72, 64, 59, 70]
    highest = 0
    for i in range(len(temps)):
        if temps[i] >= highest:
            highest = temps[i]
    print(f"Highest: {highest}")


def task9():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Lowest and which day
    lowest = 100 
    day = 0
    for i in range(len(temps)):
        if temps[i] < lowest:
            lowest = temps[i]
            day = i + 1
    print(f"Lowest: {lowest} on day {day}")


def task10():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Keep addig until done
    items = []
    while "done" not in items:
        item = input("Item (done to stop): ").lower()
        items.append(item)
    print(f" You packed {len(items) - 1}")
    for i in range(len(items) - 1):
        print(f"- {items[i]}")


def task11():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Sort both ways
    times = [48, 52, 45, 50, 47]
    print(f"Fastest first: {sorted(times, reverse=True)}\nSlowest Time: {sorted(times)}\nOriginal: {times}")

def task12():
    # Name: Aurora Tackett
    # Date: 12/9/2026
    # Program: tasks.py
    # Description: Average with a function
    numbers = [61, 58, 67, 72, 64, 59, 70]
    total = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
    av = total / len(numbers)
    print(f"Quiz average: {av / 10:.1f}\nTest average: {round(av):.1f}")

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
        print("Enter \"q\" to quit.")
        choice = input("Please type only the number: ")
        if choice == "1":
            task1()
            input()
            continue
        elif choice == "2":
            task2()
            input()
            continue
        elif choice == "3":
            task3()
            input()
            continue
        elif choice == "4":
            task4()
            input()
            continue
        elif choice == "5":
            task5()
            input()
            continue
        elif choice == "6":
            task6()
            input()
            continue
        elif choice == "7":
            task7()
            input()
            continue
        elif choice == "8":
            task8()
            input()
            continue
        elif choice == "9":
            task9()
            input()
            continue
        elif choice == "10":
            task10()
            input()
            continue
        elif choice == "11":
            task11()
            input()
            continue
        elif choice == "12":
            task12()
            input()
            continue
        elif choice.lower() == "q":
            break
        else:
            print("Please type 1 for task A, 2 for task B, or 3 for task C.")
            continue


main()