# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Set is pretty much like a list but with only unique values (No duplicates)
numbers = [1, 1, 3, 2, 5, 4, 3, 8, 6, 7, 5, 10, 9, 10]

my_set1 = set()
for num in numbers:
    my_set1.add(num)
print(f'Set 1: {my_set1}')

# Making a set comprehension for the above logic,
my_set2 = set(n for n in numbers)
print(f'Set 2: {my_set2}')  # This will print the set of unique values.













