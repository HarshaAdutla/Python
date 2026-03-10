"""In python list are mutable means we can add and modify values whenever we want."""

my_list = [2, 5, 3, 18, 1, 9, 10, 0, 8]

# Length:-
print(len(my_list))  # Prints the count of items in the list.
# Sorting a list
print(sorted(my_list))
sortedList = sorted(my_list)
print(sortedList)

# Reversing a list
# 1
reversedList = reversed(sortedList)  # This will give the location of the sorted list.
print(list(reversedList))  # We are converting it into a list here.

# 2: Reversing a list without using any builtin reversed function.
print(f'Reversed List is: {sortedList[::-1]}')

# We can access the last item in the list using negative index.
print(my_list[-1])

# When we try to access the index which doesn't exist then it will through the index error.
# print(my_list[11])  # Index 11 is not exist in my list.

# Accessing multiple values. Using start and ending indexes(end index is exclusive)
print(my_list[2: 7])  # This prints values from 2nd index to 7th index.

# We can access the values using step index also.
print(my_list[2: 9: 2])  # Step value is 2.

# Append:-
# This will add an item to the list at the end.
my_list.append("Hello")
print(my_list)

# To add item to a particular index we will use insert method.
# Insert method will take two arguments. First one will be the index and second one will be the Value.
my_list.insert(2, "Namaste")  # This will the text in the second index.
print(my_list)
# Output is: [2, 5, 'Namaste', 3, 18, 1, 9, 10, 0, 8, 'Hello']

# Extend:-
# We Use extend when we want to add multiple values to the list.
list_1 = ["Math", "Science", "Biology"]
list_2 = ["Art", "Physics"]

# If we use insert here it will insert the list_2 into the lit_1.
# inserted_list = list_1.insert(0, list_2)
# print(inserted_list)
# Output is: [['Art', 'Physics'], 'Math', 'Science', 'Biology']

# Extend method will take only one argument, and it will add values to the end of the list.
list_1.extend(list_2)
print(list_1)
# Output is: ['Math', 'Science', 'Biology', 'Art', 'Physics']

# Remove values from list:-
list_1.remove("Math")
print(list_1)
# Output is: ['Science', 'Biology', 'Art', 'Physics']

# Pop:-
# Pop will remove the last item in the list.
list_1.pop()
print(list_1)
# Output is: ['Science', 'Biology', 'Art']

# pop will return the value it removed so if assign a variable we can get that.
popped_value = list_1.pop()  # Now Art is also removed.
print(popped_value)
# Output is: Art.

list_1 = ["Math", "Science", "Biology", "Art", "Physics"]
list_1.reverse()
print(list_1)


print("**** Sorting ****")
# We have two methods to do the sorting in list. 1. sort, 2. sorted

# Sort:-
# Sort will sort the original list. So If we define a variable and applied the sort it will return none. Because the sort method will sort the
# original list itself, it returns nothing.
# We can use the sort to do the sorting. This will sort the list in alphabetical order.
list_1.sort()
print(list_1)

# And if the list contains numbers it will sort them in the ascending order.
number_list = [31, 2, 9, 8, 11, 10, 21]
number_list.sort()
print(number_list)

# We can not sort a list which contains both numbers and strings. It will through an error.
mixed_list = [31, 2, 9, 8, 11, 10, 21, "Math", "Science", "Biology", "Art", "Physics"]
# mixed_list.sort()
# print(mixed_list)


# By default, sort will sort items in the ascending order. To make it descending order we don't have to apply reverse method, we can just mention
# it in the sort method itself.

number_list.sort(reverse=True)  # This will sort the items in the descending order.
print(number_list)
# Output is: [31, 21, 11, 10, 9, 8, 2]

# Same works for the strings also. Sort the letters reverser alphabetically.
list_1.sort(reverse=True)
print(list_1)


# Sorted.
# sorted function will return the output so when we apply sorted we need to define a variable because it returns the output, and we need to store it
# in a variable.
courses = ["Math", "Science", "Biology", "Art", "Physics"]
sorted_list_1 = sorted(courses)
print(courses)

print(sorted_list_1)
# We can see the difference between both the lists in the output.


print("**** Min, Max And Sum ****")
# Min:-
# To get the minimum value form the list we can use the min function.
print(min(number_list))

# Max:-
# To get the maximum number from the list we can use the max function.
print(max(number_list))

# Sum:-
# This will print the sum of items in the list.
print(sum(number_list)) # This prints the addition of all the items in the list.

# We can use the index method to find out the index of the element in the list.
print(courses.index("Art"))
# If we try to find out index of an item which doesn't exist on the list then we will get value error.
# print(courses.index("History"))
# Output is an error: ValueError: 'History' is not in list


print("**** In Operator ****")
# If we want to check whether the item is there in the list or not. we don't want the index we just need to check it.
# Then we can use the in operator, this will print either True or False.
print("History" in courses) # False
print("Math" in courses)    # True




