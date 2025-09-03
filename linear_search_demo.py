# Build the list from user input
numbers = []
print("Enter integers one by one. Press Enter on an empty line to finish:")

while True:
    user_input = input("Enter a number: ")
    if user_input == "":  # stop on empty line
        break
    try:
        num = int(user_input)
        numbers.append(num)
    except ValueError:
        print("Please enter a valid integer.")

print("Final list:", numbers)


# Step 2: Linear search function
def linear_search(lst, target):
    for index, value in enumerate(lst):
        if value == target:
            return index  # return the position of the match
    return -1  # return -1 if not found


# Ask the user what to search for
search_input = input("Enter a number to search for: ")
try:
    target = int(search_input)
    result = linear_search(numbers, target)

    if result != -1:
        print(f"{target} found at index {result}")
    else:
        print(f"{target} not found in the list")
except ValueError:
    print("Please enter a valid integer.")
