# Start with an empty list
numbers = []

print("Enter integers one by one. Press Enter on an empty line to finish.")

while True:
    user_input = input("Enter a number: ")

    # Stop if the user submits an empty line
    if user_input == "":
        break

    # Convert input to integer and append
    try:
        num = int(user_input)
        numbers.append(num)
    except ValueError:
        print("Please enter a valid integer.")

# Display the final list
print("You entered:", numbers)
