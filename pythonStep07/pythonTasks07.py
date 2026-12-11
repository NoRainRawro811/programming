# Name: Aurora Tackett
# Date: 12/11/26 
# Program: pythonTasks07 
# Description: Every task neatly made into one coherent selectable and repeatable program. 

def error():
    print("If you're seeing this error text, one of us messed something up.")

def task1():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: First and last letter 
    word = input("Enter a word: ")
    print(f"First letter: {word[0]}\nLast letter: {word[-1]}\nLength: {len(word)}")


def task2():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Shout and whisper 
    say = input("Say something: ")
    print(say).upper()
    print(say).lower()


def task3():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Initials
    name = input("First and last name: ").strip()
    fname = name.split()[0]
    lname = name.split()[-1]
    print(f"{fname[0]}.{lname[0]}.".upper())


def task4():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Username
    name = input("First and last name: ").strip()
    year = input("Your graduation year: ").strip()
    fname = name.split()[0]
    lname = name.split()[-1]
    print("Username idea: " + f"{lname[:4]}{fname[0]}{year[-2:]}".lower())



def task5():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Count the vowels 
    sent = input("Enter a sentence: ").lower()
    words = sent.split()
    vow = 0
    for ch in sent:
        if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u":
            vow = vow + 1
    print(f"Vowels: {vow}")

def task6():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Letters, digits, and spaces 
    text = input("Enter some text: ")
    let = 0
    dig = 0
    spa = 0
    for ch in text:
        if ch.isalpha():
            let = let + 1
        if ch.isdigit():
            dig = dig + 1
        if ch.isspace():
            spa = spa + 1
    print(f"Letters: {let}\nDigits: {dig}\nSpaces: {spa}")


def task7():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Hide numbers
    message = input("Message: ")
    hidden = ""
    for ch in message:
        if ch.isdigit():
            hidden = hidden + "*"
        else:
            hidden = hidden + ch
    print(hidden)


def task8():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Backwards
    word = input("Enter a word: ").lower().strip()
    backwards = ""
    for ch in word:
        backwards = ch + backwards
    print(f"Backwards: {backwards}")
    if backwards == word:
        print("It's a palindrome!")
    else:
        print("It's not a palindrome.")


def task9():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Count the words 
    sentence = input("Enter a sentece: ")
    wordcount = len(sentence.split())
    print(f"Words: {wordcount}")
    first = sentence.split()[0]
    last = sentence.split()[-1]
    print(f"First word: {first}\nLast word: {last}")


def task10():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Yes or no 
    red = "aeiou"
    while red != "yes" and red != "no":
        red = input("Ready to start? ").lower().strip()
        if red != "yes" or red != "no":
            print("Please type yes or no.")
            continue
        if red == "yes" or red == "no":
            break
    print(f"You said {red}.")


def task11():
    # Name: Aurora Tackett
    # Date: 12/11/26 
    # Program: pythonTasks07 
    # Description: Count letter with function
    sent = input("Sentence: ").lower()
    letter = input("Letter: ").lower()
    total = 0
    def countLetter(sent, letter):
        nonlocal total
        for ch in sent:
            if ch == letter:
                total = total + 1
    countLetter(sent, letter)
    if total == 1:
        print(f"'{letter}' appears {total} time.")
    else:
        print(f"'{letter}' appears {total} times.")

def task12():
    # Name: Aurora Tackett
    # Date: 12/11/26
    # Program: pythonTasks07 
    # Description: Nonexistent 
    print("Just pick something else.")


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


if __name__ == "__main__":
    main()