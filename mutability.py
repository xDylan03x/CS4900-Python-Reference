# Create an immtutable variable such as a string
immutable_string = "I am immutable"
# Print the memory address of the immutable string
print(f"Memory address of immutable_string: {id(immutable_string)}")
# Change the immutable string
immutable_string = immutable_string.upper()
# Print the memory address of the changed immutable string. Since we created an entirely new string,
# the memory address should be different.
print(f"Memory address of changed immutable_string: {id(immutable_string)}")

# Create a mutable variable such as a list
mutable_list = [1, 2, 3]
# Print the memory address of the mutable list
print(f"Memory address of mutable_list: {id(mutable_list)}")
# Change the mutable list by appending a new element
mutable_list.append(4)
# Print the memory address of the changed mutable list. Since we modified the existing list,
# the memory address should remain the same.
print(f"Memory address of changed mutable_list: {id(mutable_list)}")


# Demonstrate this inside of a function
def modify_variable(some_str):
    some_str = some_str.upper()
    print("Inside function:", some_str)


test_string = "hello"
print("Outside function:", test_string)
modify_variable(test_string)
print("Outside function after function call:", test_string)


# The test_string remains unchanged outside the function because strings are immutable

def modify_list(some_list):
    some_list.append(4)
    print("Inside function:", some_list)


test_list = [1, 2, 3]
print("Outside function:", test_list)
modify_list(test_list)
print("Outside function after function call:", test_list)
# The test_list is changed outside the function because lists are mutable
