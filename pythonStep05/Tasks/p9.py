# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


def area(width,height):
    """
    Purp: does math find area of rectangle
    Param: width int height int
    Returns: The mathematical answers
    """
    return width * height
def peri(width,height):
    """
    Purp: does math find perimeter of rectangle
    Param: width int height int
    Returns: The mathematical answers
    """
    return width * height

width = int(input("Width: "))
height = int(input("Height: "))
print(f"Area:      {area(width,height):.1f}")
print(f"Perimeter: {peri(width,height):.1f}")




