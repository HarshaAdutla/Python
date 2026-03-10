# Sorting is same in all the data types.
# Unlike other data types the sorted function will sort the keys not the values in dictionaries.
# So when we apply and print the sorted dictionary it will print list of keys in ascending order.
# We can print them in the descending order if we want to just by passing the True as value to the reverse method.

my_dict = {'name': 'Harsha', 'age': 28, 'country': 'India'}
sorted_dict = sorted(my_dict)
print('Sorted Dictionary is \t', sorted_dict)

descending_sorted_dict = sorted(my_dict, reverse=True)
print('Descending Sorted Dict is \t', descending_sorted_dict)
