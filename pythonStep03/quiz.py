def taskA():
    # Name: Aurora Tackett
    # Date: 12/1/26
    # Program name: Overtime
    time = int(input("Hours worked: "))
    if time > 40:
        print("Overtime.")
    else:
        print("No overtime.")

def taskB():
    # Name: Aurora Tackett
    # Date: 12/1/26
    # Program name: Ticket Price
    age = int(input("Age: "))
    if age > 12:
        cost = 5
    elif age > 65:
        cost = 6
    else:
        cost = 10
    print(f"Ticket price: ${cost}")

def taskC():
    # Name: Aurora Tackett
    # Date: 12/1/26
    # Program name: Roller Coaster
    height = int(input("Height in inches: "))
    age = int(input("Age: "))
    if height >= 48 and age >= 10:
        print("You can ride!")
    else:
        print("Sorry, you cannot ride.")

def main():
    while True:
        print("Which task would you like?")
        print("1. Problem 1")
        print("2. Problem 2")
        print("3. Problem 3")
        choice = input("Please type only the number: ")
        if choice == "1":
            taskA()
            break
        elif choice == "2":
            taskB()
            break
        elif choice == "3":
            taskC()
            break
        else:
            print("Please type 1 for Problem 1, 2 for Problem 2, or 3 for Problem 3.")
            continue
main()