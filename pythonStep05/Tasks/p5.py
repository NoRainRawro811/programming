# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


def odev(num):
    global odorev
    """
    Purp: determine odd or even
    Param: 1 int
    Returns: true or false
    """
    num % 2
    if num % 2 == 0:
        odorev = "Even"
    else:
        odorev = "Odd"
    return odorev

num = int(input("Enter a number: "))
odev(num)
print(f"{num} is {odorev}")




