# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


def av3(a,b,c):
    """
    Purp: Give an average
    Param: 3 intergers
    returns: an average of the three ints"""
    return (a + b + c) / 3

a = int(input("Score 1: "))
b = int(input("Score 2: "))
c = int(input("Score 3: "))
print(f"Average: {av3(a,b,c):.0f}")

