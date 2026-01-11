# ALL LOOPS AND CONDITIONAL STATEMENTS IN ONE PROGRAM

# IF, ELIF, ELSE
num = 10
print("Number:", num)

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

print("\n----------------------")

# FOR LOOP
print("For loop example:")
for i in range(1, 6):
    print(i)

print("\n----------------------")

# WHILE LOOP
print("While loop example:")
i = 1
while i <= 5:
    print(i)
    i += 1

print("\n----------------------")

# FOR LOOP with IF condition
print("Even numbers from 1 to 10:")
for i in range(1, 11):
    if i % 2 == 0:
        print(i)

print("\n----------------------")

# BREAK statement
print("Break statement example:")
for i in range(1, 10):
    if i == 5:
        break
    print(i)

print("\n----------------------")

# CONTINUE statement
print("Continue statement example:")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("\n----------------------")

# PASS statement
print("Pass statement example:")
for i in range(1, 4):
    if i == 2:
        pass
    print(i)

print("\n----------------------")

# NESTED IF
age = 20
if age >= 18:
    if age < 60:
        print("Adult")
    else:
        print("Senior Citizen")
else:
    print("Minor")

print("\n----------------------")

# NESTED LOOP
print("Nested loop example:")
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)

print("\n----------------------")

# WHILE loop with ELSE
count = 1
while count <= 3:
    print("Count:", count)
    count += 1
else:
    print("While loop completed")

print("\n--- End of Program ---")
