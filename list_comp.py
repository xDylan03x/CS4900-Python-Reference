# Basic example
squares = [x**2 for x in range(10)]
print(squares)

# With condition
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares)

# Nested loops
pairs = [(x, y) for x in range(3) for y in range(3)]
print(pairs)

# Strings
uppercase_chars = [char.upper() for char in 'hello']
print(uppercase_chars)

# Flattening a matrix
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(flattened)