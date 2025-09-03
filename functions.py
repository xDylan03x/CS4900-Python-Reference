# Create a basic function with no parameters and no return value
def greet():
    print("Hello, World!")


greet()


# Create a function with parameters and a return value
def add(a, b):
    return a + b


result = add(5, 3)
print(result)  # Or simply print(add(5, 3))


# Create a function with default parameters
def power(base, exponent=2):
    return base ** exponent


print(power(3))  # Uses default exponent
print(power(3, 3))  # Overrides default exponent


# Create a function with variable-length arguments
def multiply(*args):
    result = 1
    for num in args:
        result *= num
    return result


print(multiply(2, 3, 4))  # Multiplies all arguments
