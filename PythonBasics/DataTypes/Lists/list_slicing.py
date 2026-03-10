my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# -10,-9,-8,-7,-6,-5,-4,-3,-2,-1
# 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
# The above two are positive and negative index's.
# Printing one item from the list using index.
print(my_list[6])

# Printing an item with a negative index.
print(my_list[-2])

# Printing from and to indexes.
# Note: it won't include the last index
print(my_list[3:8])

# We can do the same with the negative index as well.
print(my_list[-8:-4])

# Same way we can do this with both positive and negative index's.
print(my_list[1:-3])

# If we want to print starting from 1 to the end.
print(my_list[1:])  # End is non-inclusive
print(my_list[5:])
print(my_list[8:])

# It works same with the start index also.
print(my_list[:8])  # Starts from the beginning and ends at the given index(end-1)
print(my_list[:4])
print(my_list[:-1])  # Prints the entire list but not the last one.

# Step Index.
# After passing the start and end index we pass the step index.
print(f'Step list {my_list[1:8:2]}')
# Output is: Step list [1, 3, 5, 7].

# Keeping the step as 1 is equal to not specifying the step, it prints all values.
print(f'Step list {my_list[1:-1:3]}')

# We can do the negative step also.
print(f'Negative Step list {my_list[-1:2:-2]}')


# To reverse a list we can do this
print(my_list[::-1])
