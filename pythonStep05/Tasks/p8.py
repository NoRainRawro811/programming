# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 

def line(symbol,length):
    """
    Purp: lines make them
    PAram: symbols (str) and length  (int)
    Returns: Lines
    """
    return symbol * length

print(f"{line("*",10)}\n{line("-",15)}\n{line("#",5)}")

"""
    name = input("Player name: ")
    points = int(input("Points scored: "))
    bar = ""
    for count in  range(points):
        bar = bar + "*"
    print(f"{name}: {bar}")
"""