word = "Python"

print(word[0])
print(word[-1])
print(len(word))


# backspace 1

code = "MCCC-2027-SE"

print(code[5:9])
print(code[:])
print(code[0:4])

# Backspace 2

text = input("Enter some text: ").lower()

count = 0
for char in text:
    if char == "j":
        count = count + 1
print(f"The letter 'j' appears {count} times.")

# Backspace 2.5

letters = 0
digits = 0

for char in text:
    if char.isalpha():
        letters = letters + 1
    elif char.isdigit():
        digits = digits + 1
print(f"The text has {digits} digits and {letters} letters.")

# Backspace 3

hidden = ""

for char in text:
    if char.isdigit():
        hidden = hidden + "#"
    else:
        hidden = hidden + char
print(hidden)

# backspace 4

answer = input("Continue? ").strip().lower()

if answer == "yes":
    print("Coninuing. Insert $0.25")
else:
    print("Game over!")

# Backspace 5

sentence = "christmas time is here"
words = sentence.split()

print(words)


