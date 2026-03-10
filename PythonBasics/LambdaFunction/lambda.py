"""
Lambda creates an anonymous function which take multiple arguments and one expression.

"""


# Normal Function:-

def addition_of_numbers(x, y):
    return x + y


print(addition_of_numbers(4, 8))

addition = lambda x, y: x + y

"Using lambda function we can perform this operation in one single line."
numbers = [1, 2, 3, 4, 5]

# Performing square of numbers.
squared_numbers = map(lambda x: x * 2, numbers)
print(list(squared_numbers))

# Filtering even numbers.
evenNumbers = filter(lambda x: x % 2 == 0, numbers)
print(list(evenNumbers))
