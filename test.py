print("-" * 20)
print("Test.py")
print("-" * 20)


# Name: Aurora Tackett
# Date: 26-11-09
# program: Working with print
# Description: We are learning how to use the print
# statement in python and that's literally it.

print("this is a \"print\" statement.")
input()
print("Wow, good job, you pressed enter.")

def test01():
    name = input("What is your name? ")
    age = input("How old are you? ")

    if age == "":
        age = 17
        age = int(age)
    next_year = age + 1
    print(f"Hello, {name}!")
    print(f"Next year, you will be {next_year}")

    temp = float(input("Tempurature: "))

    if temp <= 32:
        print("It's freezing, wear a coat.")
    elif temp <= 60:
        print("It's cold, maybe wear a light jacket.")
    elif temp <= 80:
        print("Don't wear a coat, please.")
    elif temp >= 100:
        print("WHERE THE HAIL DO YOU LIVE A DESERT!?")
    else:
        print("It's warm, you're fine.")

    total = 0 
    for item in range(1,4):
        price = float(input(f"Price of an item {item}: "))
        total = total + price

    print(f"Total is: ${total:.2f}")

    rating = int(input("Rate your teacher (1-5): "))

    while rating < 1 or rating > 5:
        print("Please choose a value between 1 to 5.")
        rating = int(input("Rate your teacher (1-5): "))

    print(f"Thanks for the rating of {rating}!")

test01()