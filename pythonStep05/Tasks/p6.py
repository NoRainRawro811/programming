# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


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

score = int(input("Score: "))
print(f"Letter grade: {let_grade(score)}")



