# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


def calc_tip(bill, percent):
    """Purpose: Work out the tip on a restaurant bill.
    Parameters: bill (float) - the bill amount
                percent (int) - the tip percent, ex. 20
    Returns: The tip amount (float)
    """
    return bill * (percent / 100)

bill = float(input("Bill amount: "))
percent = int(input("Tip percent: "))
print(f"Tip ${calc_tip(bill, percent):.2f}")





