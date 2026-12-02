print("-" * 32)
def print_welcome():
    print("Welcome to software engineering")
    print("-" * 32)

print_welcome()

def greet(name):
    print(f"Hello, {name}")

greet("Grant")

def print_score(name, score):
    print(f"{name} scored {score}")

print_score("Jacob", 46)
print_score("Fetty", 47)

def add_tax(price):
    total = price * 1.07
    return total

cost = add_tax(111.00)
print(f"Ian's jacket would cost ${cost:.2f}.")

def double(number):
    return number * 2

print(f"The total is: {double(4) + double(10)}")