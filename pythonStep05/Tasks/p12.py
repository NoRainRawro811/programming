# Name: Aurora Tackett
# Date: 12/2/26
# Program: p#
# Description: python problem 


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






