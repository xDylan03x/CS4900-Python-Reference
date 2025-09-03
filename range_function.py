# Note that the upper limit is exclusive.

print("From 0 to 5:")
for i in range(5):
    print(i)

print("From 2 to 6:")
for i in range(2, 6):
    print(i)

print("Even numbers from 0 to 10:")
for i in range(0, 10, 2):
    print(i)

print("Even numbers from 10 to 0 (backwards):")
for i in range(10, 0, -2):
    print(i)

# Using range to create a list
nums = list(range(5))
print(nums)

# Indexing a list (can also use enumerate)
fruits = ["apple", "banana", "cherry"]
for i in range(len(fruits)):
    print(i, fruits[i])