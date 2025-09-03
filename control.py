# ranching with if-elif-else
x = int(input("Enter a number: "))

if x > 0:
    print("Positive")
elif x == 0:
    print("Zero")
else:
    print("Negative")

print()

# For loop with continue and break
print("Counting numbers, skipping 3, stopping at 7:")
for i in range(1, 10):
    if i == 3:
        continue  # skip this iteration
    if i == 7:
        break  # exit the loop entirely
    print(i)
print("Loop ended.")

print()

# While loop with pass
print("Decreasing counter:")
counter = 5
while counter > 0:
    if counter == 2:
        pass  # do nothing
    print("Counter =", counter)
    counter -= 1

print()

fruits = ["apple", "banana", "cherry", "date"]
print("Iterating over a list of fruits:")
for fruit in fruits:
    print(fruit)
