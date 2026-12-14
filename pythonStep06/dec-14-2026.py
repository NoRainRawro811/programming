# Name: Aurora Tackett
# Date: 12/14/26
# Program Price list 
# Desc: Ask for a price and prints formatted as $


def getPrices(count):
    prices = []
    for i in range(count):
        price = float(input(f"Price {i + 1}: "))
        prices.append(price)
    return prices


def printPrices(prices):
    for i in range(len(prices)):
        print(f"Item {i + 1}: ${prices[i]:.2f}")

prices = getPrices(4)
printPrices(prices)

