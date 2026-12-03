# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


def fah(cel):
    """
    Purp: change celcius to fahrenheit 
    Param: celcius int
    Returns: Math answer
    """
    return cel * 9 / 5 + 32

print("Celcius  Fahrenheit")
for cel in range(0,101,20):
    print(f"{cel:<9}{fah(cel)}")




