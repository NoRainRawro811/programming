# Lists - a data structure in python

snacks = ["chips", "pretzels", "popcorn", "raw iron"]
scores = [78, 92, 75, 100]

print(snacks)
print(scores)
print(snacks[0])
print(f"My favorite type of snack has to be {snacks[3]}")
print(snacks[-1])

# Backspace 1
print("")
names = []

names.append("Aurora")
print(names[0])
names.append("Hailey")
names.append("Gregorious")
print(names)
names.append("Grant")

print(f"There are {len(names)} names.")

# Backspace 2 
print("")

prices = [2.50, 1.25, 3.00]

for i in prices:
    print(f"${i:.2f}")

# Backspace 3
print("")

snack = snacks

for i in range(len(snack)):
    if i >= 3:
        print(f"I like {snack[i]}.")
    # print(f"{i + 1}. {snack[i]}")
    else:
        print(f"I like {snack[i]}, and ")
for i in range(len(snack)):
    print(f"{i + 1}. {snack[i]}")


# Backspace 4 
print("")
"""
scores = []

how_many = int(input("How many scores? "))

for count in range(how_many):
    score = int(input("Score: "))
    scores.append(score)

print(scores)
"""
# Backspace 5
print("")

scores = [90, 85, 77, 62, 100]

total = 0
passing = 0
for score in scores:
    total = total + score
    if score >= 70:
        passing = passing + 1
        pass
    
average = total / len(scores)
print(int(average))
print(f"Total: {total}")
print(f"Average: {average:.1f}")
print(f"Passing: {passing}")

# Backspace 6 
print("")

scores = [90, 85, 77, 62, 100]

highest = scores[0]
print(scores[0])
for score in scores:
    if score > highest:
        highest = score
    
print(f"Highest = {highest}")

# Backspace 7
print("")

print(scores)
print(sorted(scores))
print(sorted(scores, reverse=True))

# Done! 

print(sorted("Hello, World!", reverse=True))




