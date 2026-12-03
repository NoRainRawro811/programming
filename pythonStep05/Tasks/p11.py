# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


def bigger(a,b):
    """
    Purp: says what is bigger
    Param: a int and b int
    Returns: bigger number
    """
    if a > b:
        result = a
    elif a < b:
        result = b
    elif a == b:
        result = "Nonexistent"
    else:
        result = print("idfk")
    return result


a = int(input("First number: "))
b = int(input("Second number: "))
print(f"The bigger number is {bigger(a,b)}")


