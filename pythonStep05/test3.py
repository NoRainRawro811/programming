def area_print(width, length):
    print(width * length)
    print("Test")

def area_return(width, length):
    return width * length
    print("Test")

room = area_return(7, 10)

area_print(7, 10)
area_return(7, 10)
print(room)
area_return(7, 10)
print(f"Two rooms: {room} sq ft each, or {room * 2} in total.")

#Backspace 1
print("")

def calc_tip(bill, percent):
    """Purpose: Work out the tip on a restaurant bill.
    Parameters: bill (float) - the bill amount
                percent (int) - the tip percent, ex. 20
    Returns: The tip amount (float)
    """
    return bill * (percent / 100)

print(f"Tip ${calc_tip(120, 25):.2f}")

#backspace 2
print("")

def let_grade(score):
    """

    Purpose: Turns a number score to a letter grade (american grading scale)
    parameters: score (int) from 0-100
    returns: the letter grade of the score 

    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    elif score < 60:
        return "F"

for score in [50, 73, 81, 79, 64]:
    print(f"{score}: {let_grade(score)}")

#backspace 3
print("")

def totalprice(price, quantity):
    """
    docstring
    """
    return price * quantity

def main():
    """
    Purp: runs program
    Param: N/A
    Ret: N/A
    """
    #input
    price = float(input("Price: "))
    quantity = int(input("Amount: "))
    total = totalprice(price, quantity)
    print(f"Subtotal: ${total:.2f}")

# Start the program 
if __name__ == "__main__":
    main()

