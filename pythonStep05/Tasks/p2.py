# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 

def greet(name):
    """
    Purp: greeting
    Param: name string
    returns: a print statement
    """
    return name

count = 0
for i in range (1,4):
    if count == 0:
        name = "Avery"
    elif count == 1:
        name = "Blake"
    elif count == 2:
        name = "Casey"
    print(f"Hello, {greet(name)}! Welcome to the class.")
    count = count + 1
