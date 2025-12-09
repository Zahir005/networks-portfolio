# Task 1: 
for i in range(1, 11):
    print(i)


# Task 2: 
for i in range(2, 11, 2):
    print(i)


# Task 3 

a, b = 0, 1  # Starting values for the Fibonacci sequence.
count = 0
while count < 5:
    print(a)
    a, b = b, a + b  # Update the sequence.
    count += 1