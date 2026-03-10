# Tuples are immutable, means once we define values we can update them.
# Tuple almost looks exactly like a list but the difference is tuples are enclosed in parentheses
# Differences:
# Mutable:-
list_1 = ["Science", "Math", "Physics", "Telugu"]
list_2 = list_1
print("**** Mutable: Lists ****")
print(list_1)
print(list_2)
# Both list are same now. Now I will update one value in the fist list.
list_1[0] = "Art"
print(list_1)
print(list_1)
# List's are updated now.

print("**** Immutable ****")
tuple_1 = ("Science", "Math", "Physics", "Telugu")
tuple_2 = tuple_1
print(tuple_1)
print(tuple_2)
# Both the tuples are same. Now I will try to update value and will get a type error.
# tuple_1[0] = "Hindi"
print(tuple_1)
# Output is: 'tuple' object does not support item assignment


"""
If we want to do iterations and data modifications we can use the lists but if we want to just iterate and use the data then we can use tuples so we 
can't mess up the data
"""

"""**** Sorting Tuples ****"""
# We can not apply sort() method on tuples directly we can only use the sorted function.
my_tup = (10, 2, 3, 12)
# my_tup.sort()   # This doesn't work.
sorted_tuple = sorted(my_tup)
print('Sorted Tuple is\t', sorted_tuple)

