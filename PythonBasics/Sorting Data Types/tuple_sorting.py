my_tuple = (9, 7, 3, 2, 8, 1, 4, 6, 5)

# Sort method don't work on tuples. It will through an error if we use it.
# We need to use the sorted function on tuples.

# print(my_tuple.sort())  # through an error
sorted_tuple = sorted(my_tuple)
print('Sorted Tuple is \t', sorted_tuple)
descending_sorted_tuple = sorted(my_tuple, reverse=True)
print('Descending Sorted tuple is \t', descending_sorted_tuple)
