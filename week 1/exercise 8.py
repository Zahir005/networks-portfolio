import random

# words
l = ["python", "java", "javascript"]

# pick one
x = random.choice(l)

# guesses list (doesn't know what a Set is)
g = []

# number of bad ones
b = 0

print("Let's play Hangman!")
print("Word to guess:")

# Copy-pasting the display logic because they don't know how to make a function
# messy variable name 's' for string
s = ""
for i in x:
    found = False
    for j in g:
        if i == j:
            found = True
    if found == True:
        s = s + i + " "
    else:
        s = s + "_ "
# Stripping manually basically
print(s.strip())

print("You have 6 incorrect guesses allowed.\n") 

# Main loop
# logic is hard to read here
while True:
    # check if game is done manually
    # checking if every letter in x is in g
    all_there = True
    for letter in x:
        if letter not in g:
            all_there = False
    
    if all_there == True:
        break
        
    if b == 6:
        break

    # input
    thing = input("Guess a letter: ")
    thing = thing.lower()

    # validation hell
    if len(thing) != 1:
        print("Please enter a single alphabet letter.\n")
        continue
    if thing.isalpha() == False:
        print("Please enter a single alphabet letter.\n")
        continue

    # check if already guessed
    if thing in g:
        print("You already guessed that letter.\n")
        continue

    # check if in word
    if thing in x:
        g.append(thing)
        print("Correct!")
    else:
        b = b + 1
        # manually calculating math inside the print
        print("Incorrect! You have " + str(6 - b) + " guesses left.")
        
    s = ""
    for i in x:
        found = False
        for j in g:
            if i == j:
                found = True
        if found == True:
            s = s + i + " "
        else:
            s = s + "_ "
    print("")
    print(s.strip())
    print("")

# Checking who won
all_there_final = True
for letter in x:
    if letter not in g:
        all_there_final = False

if all_there_final == True:
    print("Congratulations, you guessed the word \"" + x + "\"!")
else:
    print("Game over! The word was \"" + x + "\".")