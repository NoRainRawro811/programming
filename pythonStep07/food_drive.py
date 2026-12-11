# Name: Aurora Tackett 
# Date: 12/11/26 
# Program: food_drive
# Desc: Solving a problem of some sort 

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
MAX_CANS = 200
GOAL = 300


def getcans():
    count = 0
    for i in DAY_NAMES:
        cans = int(input(f"{DAY_NAMES[i]} cans (0-200):"))
        if cans > 200 or cans < 0:
            print("Enter a number 0-200.")
            cans = int(input(f"{DAY_NAMES[i]} cans (0-200):"))
    count = count + cans




def main():
    pass

if __name__ == "__main__":
    main()

